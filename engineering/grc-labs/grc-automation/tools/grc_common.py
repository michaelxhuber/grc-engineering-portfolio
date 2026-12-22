from __future__ import annotations

import csv
import html
import json
import re
import unicodedata
import zipfile
from collections import Counter
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Iterable, Mapping, Sequence


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASETS = PROJECT_ROOT / "datasets"
REPORTS = PROJECT_ROOT / "reports"


def display_path(value: str | Path) -> str:
    """Return a repo-relative POSIX path when under PROJECT_ROOT, else the filename."""
    path = Path(value)
    try:
        return path.resolve().relative_to(PROJECT_ROOT).as_posix()
    except ValueError:
        return path.name


def read_csv(path: Path, required_columns: Sequence[str]) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:  # Excel starts its CSV files with a BOM
        reader = csv.DictReader(handle)
        fieldnames = reader.fieldnames or []
        duplicates = [name for name, count in Counter(fieldnames).items() if count > 1]
        if duplicates:
            raise ValueError(f"{path} has duplicate columns: {', '.join(duplicates)}")
        missing = [column for column in required_columns if column not in fieldnames]
        if missing:
            raise ValueError(f"{path} is missing required columns: {', '.join(missing)}")
        rows = []
        for line_number, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(f"{path}:{line_number} has more values than columns")
            rows.append({key: (value or "").strip() for key, value in row.items()})
        return rows


def spreadsheet_safe(value: object) -> object:
    """Prevent text cells from being interpreted as spreadsheet formulas."""
    if not isinstance(value, str):
        return value
    stripped = value.lstrip()
    if stripped.startswith(("=", "+", "-", "@")):
        return f"'{value}"
    return value


def write_csv(path: Path, rows: Sequence[Mapping[str, object]], fieldnames: Sequence[str]) -> None:
    ensure_parent(path)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: spreadsheet_safe(row.get(field, "")) for field in fieldnames})


def read_json(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def write_markdown(path: Path, content: str) -> None:
    ensure_parent(path)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def parse_date(value: str) -> date | None:
    value = (value or "").strip()
    if not value:
        return None
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Unsupported date format: {value}")


def parse_int(value: str, default: int | None = None) -> int:
    value = (value or "").strip()
    if not value:
        if default is not None:
            return default
        raise ValueError("Expected an integer, got a blank value")
    try:
        parsed = Decimal(value)
    except InvalidOperation as error:
        raise ValueError(f"Expected an integer, got: {value}") from error
    if not parsed.is_finite() or parsed != parsed.to_integral_value():
        raise ValueError(f"Expected an integer, got: {value}")
    return int(parsed)


def parse_bool(value: str) -> bool:
    normalized = (value or "").strip().lower()
    if not normalized:
        return False
    if normalized in {"true", "yes", "y", "1"}:
        return True
    if normalized in {"false", "no", "n", "0"}:
        return False
    raise ValueError(f"Expected a boolean, got: {value}")


def today_from_arg(value: str | None) -> date:
    return parse_date(value) if value else date.today()


def days_old(as_of: date, value: str) -> int | None:
    parsed = parse_date(value)
    if parsed is None:
        return None
    return (as_of - parsed).days


def status_label(score: int) -> str:
    if score >= 16:
        return "Critical"
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"


def markdown_cell(value: object) -> str:
    """Render untrusted data as one inert Markdown table cell."""
    escaped = html.escape(str(value), quote=False)
    return (
        escaped.replace("\\", "\\\\")
        .replace("|", "\\|")
        .replace("\r\n", "<br>")
        .replace("\n", "<br>")
        .replace("\r", "<br>")
    )


def markdown_table(rows: Sequence[Mapping[str, object]], columns: Sequence[str]) -> str:
    if not rows:
        return "_No records._"
    header = "| " + " | ".join(columns) + " |"
    separator = "| " + " | ".join("---" for _ in columns) + " |"
    lines = [header, separator]
    for row in rows:
        values = [markdown_cell(row.get(column, "")) for column in columns]
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


def bullet_list(items: Iterable[str]) -> str:
    items = list(items)
    if not items:
        return "- None"
    return "\n".join(f"- {item}" for item in items)


def xml_escape(value: object) -> str:
    return html.escape(str(value), quote=True)


def safe_filename_stem(value: str, fallback: str = "unnamed") -> str:
    """Convert a label to a portable, lowercase filename stem."""
    normalized = unicodedata.normalize("NFKC", value).casefold()
    stem = re.sub(r"-+", "-", "".join(char if char.isalnum() else "-" for char in normalized)).strip("-")
    return stem or fallback


def unique_filename_stems(values: Iterable[str]) -> dict[str, str]:
    """Return deterministic, collision-free stems for distinct labels."""
    stems = {}
    used = set()
    for value in sorted(set(values)):
        base = safe_filename_stem(value)
        candidate = base
        suffix = 2
        while candidate in used:
            candidate = f"{base}-{suffix}"
            suffix += 1
        stems[value] = candidate
        used.add(candidate)
    return stems


def write_simple_xlsx(
    path: Path,
    rows: Sequence[Mapping[str, object]],
    columns: Sequence[str],
    sheet_name: str = "Sheet1",
) -> None:
    """Write a small valid XLSX workbook without third-party dependencies."""
    ensure_parent(path)
    sheet_name = sheet_name[:31] or "Sheet1"

    def cell_ref(column_number: int, row_number: int) -> str:
        result = ""
        n = column_number
        while n:
            n, remainder = divmod(n - 1, 26)
            result = chr(65 + remainder) + result
        return f"{result}{row_number}"

    sheet_rows = []
    all_rows = [{column: column for column in columns}] + list(rows)
    for row_index, row in enumerate(all_rows, start=1):
        cells = []
        for column_index, column in enumerate(columns, start=1):
            value = row.get(column, "")
            cells.append(
                f'<c r="{cell_ref(column_index, row_index)}" t="inlineStr">'
                f"<is><t>{xml_escape(value)}</t></is></c>"
            )
        sheet_rows.append(f'<row r="{row_index}">{"".join(cells)}</row>')

    worksheet = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        f"<sheetData>{''.join(sheet_rows)}</sheetData>"
        "</worksheet>"
    )
    workbook = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        f'<sheets><sheet name="{xml_escape(sheet_name)}" sheetId="1" r:id="rId1"/></sheets>'
        "</workbook>"
    )
    workbook_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>'
        "</Relationships>"
    )
    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
        "</Relationships>"
    )
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
        '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        "</Types>"
    )

    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types)
        archive.writestr("_rels/.rels", root_rels)
        archive.writestr("xl/workbook.xml", workbook)
        archive.writestr("xl/_rels/workbook.xml.rels", workbook_rels)
        archive.writestr("xl/worksheets/sheet1.xml", worksheet)
