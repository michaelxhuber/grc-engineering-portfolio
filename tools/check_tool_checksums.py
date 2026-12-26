#!/usr/bin/env python3
"""Fail when a tool download in checks.yml lacks a repository-pinned checksum.

A curl/wget download in a ``run:`` step, on any host and in any YAML
quoting this parser recognises, must be verified by a real (non-comment)
``sha256sum --check`` pipeline that uses a digest stored in this
repository, after the download and before the downloaded file is first
used. A checksum file downloaded from the same release does not count:
the digest must be stored here, either as a declared ``*_SHA256``
variable or as a literal 64-hex digest in the verification command
itself. This is a heuristic line parser, not a full YAML or shell
parser, so it cannot recognise every deliberate trick.
"""

from __future__ import annotations

import json
import pathlib
import re
import shlex

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "checks.yml"
CHECKSUM_DECLARATION = re.compile(
    r"""^\s*["']?([A-Z][A-Z0-9_]*_SHA256)["']?\s*(?::|=)\s*["']?([0-9a-f]{64})["']?\s*(?:#.*)?$""",
    re.MULTILINE,
)
CHECKSUM_REFERENCE = re.compile(r"\$\{?([A-Z][A-Z0-9_]*_SHA256)\b\}?")
LITERAL_DIGEST = re.compile(r"(?<![0-9a-fA-F])([0-9a-f]{64})(?![0-9a-fA-F])")
DOWNLOAD_URL = re.compile(r"https?://[^\s\"'\\|;&<>]+", re.IGNORECASE)
CHECKSUM_ASSET = re.compile(
    r"(?:checksums?\.txt|\.sha(?:256|512))(?:[?#\"'\\\s]|$)", re.IGNORECASE
)
RUN_KEY = re.compile(r"""^(\s*)(?:-\s*)?["']?run["']?\s*:\s*(.*)$""")
# Block scalar header: | or >, chomping (+/-) and an explicit indentation
# indicator (1-9) in either order, then an optional comment: |2, >-2, |+2.
BLOCK_SCALAR = re.compile(r"[|>](?:[+-][1-9]?|[1-9][+-]?)?(?:\s+#.*)?")
ENV_ENTRY = re.compile(r"""^(\s*)["']?([A-Z][A-Z0-9_]*_SHA256)["']?\s*:\s*(.*?)\s*$""")
ENV_FLOW_ENTRY = re.compile(
    r"""["']?([A-Z][A-Z0-9_]*_SHA256)["']?\s*:\s*("[^"]*"|'[^']*'|[^,}\s]+)"""
)
STEP_START = re.compile(r"""^      - (?:["']?(?:name|run|uses)["']?\s*:|&|\*)""")
INFORMATIONAL = {"echo", "printf", "ls", "file", "stat", "test", "[", "true", ":"}
WRAPPERS = {"sudo", "command", "env", "nohup", "nice"}


def strip_shell_comment(line: str) -> str:
    """Remove a trailing shell comment, respecting quotes.

    A ``#`` only starts a comment outside quotes at the start of a word,
    so URL fragments and quoted ``#`` characters survive.
    """
    quote = ""
    escaped = False
    for index, char in enumerate(line):
        if escaped:
            escaped = False
            continue
        if char == "\\" and quote != "'":
            escaped = True
            continue
        if quote:
            if char == quote:
                quote = ""
            continue
        if char in "\"'":
            quote = char
        elif char == "#" and (index == 0 or line[index - 1] in " \t;|&()"):
            return line[:index].rstrip()
    return line


def split_operators(command: str) -> list[tuple[str, str]]:
    """Split a shell command into pipelines with the operator before each.

    Quote-aware, so ``echo "a | b"`` stays one pipeline and a commented or
    quoted ``sha256sum --check`` cannot pose as a real verification.
    Returns ``(operator_before, pipeline_text)`` pairs; the first operator
    is ``""``. Pipes stay inside a pipeline.
    """
    parts: list[tuple[str, str]] = []
    operator = ""
    current: list[str] = []
    quote = ""
    escaped = False
    index = 0
    while index < len(command):
        char = command[index]
        if escaped:
            current.append(char)
            escaped = False
            index += 1
            continue
        if char == "\\" and quote != "'":
            current.append(char)
            escaped = True
            index += 1
            continue
        if quote:
            current.append(char)
            if char == quote:
                quote = ""
            index += 1
            continue
        if char in "\"'":
            quote = char
            current.append(char)
            index += 1
            continue
        two = command[index:index + 2]
        if two in {"&&", "||"}:
            parts.append((operator, "".join(current).strip()))
            operator = two
            current = []
            index += 2
            continue
        if char == ";" or (char == "&" and not "".join(current).rstrip().endswith(">")):
            # A single & backgrounds the command; >&2 / &> are redirections.
            if command[index + 1:index + 2] == ">":
                current.append(char)
                index += 1
                continue
            parts.append((operator, "".join(current).strip()))
            operator = char
            current = []
            index += 1
            continue
        current.append(char)
        index += 1
    parts.append((operator, "".join(current).strip()))
    return [(op, text) for op, text in parts if text]


def split_pipe(pipeline: str) -> list[str]:
    """Split a pipeline into its commands, quote-aware."""
    segments: list[str] = []
    current: list[str] = []
    quote = ""
    escaped = False
    for char in pipeline:
        if escaped:
            current.append(char)
            escaped = False
            continue
        if char == "\\" and quote != "'":
            current.append(char)
            escaped = True
            continue
        if quote:
            current.append(char)
            if char == quote:
                quote = ""
            continue
        if char in "\"'":
            quote = char
            current.append(char)
        elif char == "|":
            segments.append("".join(current).strip())
            current = []
        else:
            current.append(char)
    segments.append("".join(current).strip())
    return [segment for segment in segments if segment]


def tokens(segment: str) -> list[str]:
    try:
        return shlex.split(segment)
    except ValueError:
        return segment.replace('"', " ").replace("'", " ").split()


def command_word(segment: str) -> str:
    """The program a shell segment runs, past wrappers and assignments."""
    words = tokens(segment.lstrip(" ("))
    index = 0
    while index < len(words):
        word = words[index].rsplit("/", 1)[-1]
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", words[index], flags=re.DOTALL):
            index += 1
            continue
        if word in WRAPPERS:
            index += 1
            continue
        if word == "timeout":
            index += 1
            while index < len(words) and re.fullmatch(r"-\S+|\d+(?:\.\d+)?[smhd]?", words[index]):
                index += 1
            continue
        return word
    return ""


def unquote_yaml_scalar(value: str) -> str:
    """Undo YAML quoting of an inline ``run:`` value."""
    value = value.strip()
    if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
        try:
            return str(json.loads(value))
        except ValueError:
            return value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    if len(value) >= 2 and value[0] == "'" and value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def _is_stored_value(value: str) -> bool:
    """A literal 64-hex digest, quoted or not, with an optional comment."""
    value = value.strip()
    if value[:1] in {"\'", '"'}:
        end = value.find(value[0], 1)
        if end < 0:
            return False
        rest = value[end + 1:].strip()
        return re.fullmatch(r"[0-9a-f]{64}", value[1:end]) is not None and (
            not rest or rest.startswith("#")
        )
    return re.fullmatch(r"[0-9a-f]{64}(?:\s+#.*)?", value) is not None


def env_overrides(lines: list[str], max_indent: int | None = None) -> set[str]:
    """``*_SHA256`` names an ``env:`` entry sets to a non-stored value.

    A step-level ``env:`` entry such as ``${{ vars.TOOL_SHA256 }}``
    shadows the digest stored at workflow level, so the value checked
    against is no longer the stored one. Lines inside a ``run:`` block
    are shell, not env entries, and are skipped. With ``max_indent``,
    only entries at or above that indentation count (workflow/job env).
    """
    overridden: set[str] = set()
    index = 0
    while index < len(lines):
        line = lines[index]
        match = RUN_KEY.match(line)
        index += 1
        if match:
            if BLOCK_SCALAR.fullmatch(match[2].strip()):
                # Skip the block by its content indentation: the first
                # non-blank line sets it, so an env: key after an unnamed
                # "- run: |" step (whose key sits at the step indent) is
                # still seen once the block dedents below the content.
                content_indent = None
                while index < len(lines):
                    following = lines[index]
                    if following.strip():
                        indent = len(following) - len(following.lstrip())
                        if content_indent is None:
                            content_indent = indent
                        elif indent < content_indent:
                            break
                    index += 1
            continue
        entry = ENV_ENTRY.match(line)
        if entry and (max_indent is None or len(entry[1]) <= max_indent):
            if not _is_stored_value(entry[3]):
                overridden.add(entry[2])
        elif re.match(r"\s*[\"']?env[\"']?\s*:\s*\{", line):
            indent = len(line) - len(line.lstrip())
            if max_indent is None or indent <= max_indent:
                overridden |= {
                    name for name, value in ENV_FLOW_ENTRY.findall(line)
                    if not _is_stored_value(value)
                }
    return overridden


def run_pipelines(block: str) -> list[tuple[str, str]]:
    """Ordered shell pipelines from the ``run:`` content of one step.

    Only ``run:`` values count, inline (quoted or not) or block scalars,
    so a step name or a comment cannot pose as a download or a check.
    ``bash -c '...'`` / ``eval '...'`` bodies are expanded in place.
    """
    shell_lines: list[str] = []
    lines = block.splitlines()
    index = 0
    while index < len(lines):
        match = RUN_KEY.match(lines[index])
        if not match:
            index += 1
            continue
        indent = lines[index].index("run", len(match[1]))
        value = match[2].strip()
        index += 1
        if BLOCK_SCALAR.fullmatch(value):
            while index < len(lines):
                line = lines[index]
                if line.strip() and len(line) - len(line.lstrip()) <= indent:
                    break
                shell_lines.append(line.strip())
                index += 1
        elif value:
            shell_lines.append(unquote_yaml_scalar(value))
    pipelines: list[tuple[str, str]] = []
    pending = ""
    for line in shell_lines:
        stripped = strip_shell_comment(line.strip())
        if not stripped:
            continue
        pending = f"{pending} {stripped.rstrip(chr(92)).strip()}".strip() if pending else stripped.rstrip("\\").strip()
        if stripped.endswith("\\"):
            continue
        pipelines.extend(split_operators(pending))
        pending = ""
    if pending:
        pipelines.extend(split_operators(pending))
    expanded: list[tuple[str, str]] = []
    for operator, pipeline in pipelines:
        segments = split_pipe(pipeline)
        inner = ""
        if len(segments) == 1 and command_word(segments[0]) in {"bash", "sh", "eval"}:
            words = tokens(segments[0])
            if "-c" in words and words.index("-c") + 1 < len(words):
                inner = words[words.index("-c") + 1]
            elif command_word(segments[0]) == "eval" and len(words) > 1:
                inner = " ".join(words[1:])
        if inner:
            # The wrapper itself neither downloads nor uses the file; the
            # commands inside it do, in order.
            inner_pipelines = split_operators(strip_shell_comment(inner))
            if inner_pipelines:
                expanded.append((operator, inner_pipelines[0][1]))
                expanded.extend(inner_pipelines[1:])
        else:
            expanded.append((operator, pipeline))
    return expanded


def shell_commands(block: str) -> list[str]:
    """The step's shell pipelines as plain strings, in order."""
    return [pipeline for _operator, pipeline in run_pipelines(block)]


def output_path(segment: str, urls: list[str]) -> str | None:
    """Where a curl/wget segment writes the download, if anywhere."""
    words = tokens(segment)
    program = command_word(segment)
    for index, word in enumerate(words):
        value = None
        if word in {"-o", "--output"} or (program == "wget" and word in {"-O", "--output-document"}):
            value = words[index + 1] if index + 1 < len(words) else None
        elif word.startswith("--output=") or word.startswith("--output-document="):
            value = word.split("=", 1)[1]
        elif re.fullmatch(r"-[A-Za-z]*o", word) and program == "curl":
            value = words[index + 1] if index + 1 < len(words) else None
        elif re.fullmatch(r"-[A-Za-z]*o.+", word) and program == "curl":
            value = word[word.index("o") + 1:]
        elif re.fullmatch(r"-[A-Za-z]*O.+", word) and program == "wget":
            value = word[word.index("O") + 1:]
        if value:
            return value
    if program == "curl" and any(re.fullmatch(r"-[A-Za-z]*O", word) for word in words):
        return urls[0].split("?", 1)[0].rstrip("/").rsplit("/", 1)[-1] if urls else None
    if program == "wget" and urls:
        return urls[0].split("?", 1)[0].rstrip("/").rsplit("/", 1)[-1]
    redirect = re.search(r">>?\s*([^\s|;&]+)", segment)
    if redirect:
        return redirect.group(1).strip("\"'")
    return None


def references_output(line: str, target: str) -> bool:
    """Match the complete shell word, not a filename that only contains it."""
    target = target.strip("'").strip('"')
    normalised = re.sub(r"\$\{(\w+)\}", r"$\1", line)
    target = re.sub(r"\$\{(\w+)\}", r"$\1", target)
    prefix = r"(?:\./)?" if not target.startswith(("/", "$")) else ""
    pattern = rf"(?<![A-Za-z0-9_./$-]){prefix}{re.escape(target)}(?![A-Za-z0-9_./-])"
    return re.search(pattern, normalised) is not None


def is_verification(pipeline: str, target: str, declared: set[str]) -> tuple[bool, list[str], bool]:
    """A real sha256sum --check pipeline using a repository-stored digest.

    The third value says the pipeline tried to verify this file at all, so
    a sidecar or undeclared digest is reported as such, not as a use.
    """
    segments = split_pipe(pipeline)
    checks = [
        segment for segment in segments
        if command_word(segment) == "sha256sum"
        and re.search(r"(?:^|\s)(?:--check|-c)(?:\s|$)", segment)
    ]
    if not checks or not references_output(pipeline, target):
        return False, [], False
    refs = set(CHECKSUM_REFERENCE.findall(pipeline))
    if refs & declared or LITERAL_DIGEST.search(pipeline):
        return True, [], True
    return False, sorted(refs - declared), True


def check_workflow(text: str) -> list[str]:
    """Return errors for downloads without a stored checksum check before use."""
    # A workflow- or job-level env entry (indented at most 6) that sets a
    # digest to a non-stored value shadows the stored one for its steps.
    declared = {name for name, _value in CHECKSUM_DECLARATION.findall(text)} - env_overrides(
        text.splitlines(), max_indent=6
    )
    errors: list[str] = []
    step_name = "(workflow header)"
    step_lines: list[str] = []

    def inspect(lines: list[str], name: str) -> None:
        pipelines = run_pipelines("\n".join(lines))
        # Overwriting a stored digest from a downloaded file, or reading it
        # in, means the value checked against is no longer the stored one.
        overwritten = {
            name
            for _operator, pipeline in pipelines
            for name in re.findall(
                r"(?:^|\s)(?:export\s+)?([A-Z][A-Z0-9_]*_SHA256)="
                r"(?![\"']?[0-9a-f]{64}[\"']?(?:\s|$))",
                pipeline,
            )
        } | {
            name
            for _operator, pipeline in pipelines
            if command_word(split_pipe(pipeline)[0]) == "read"
            for name in re.findall(r"\b([A-Z][A-Z0-9_]*_SHA256)\b", pipeline)
        }
        stored = declared - overwritten - env_overrides(lines)
        for position, (_operator, pipeline) in enumerate(pipelines):
            for segment in split_pipe(pipeline):
                if command_word(segment) not in {"curl", "wget"}:
                    continue
                if re.search(r"(?:^|\s)(?:--version|--help|-V|-h)(?:\s|$)", segment):
                    continue
                urls = [url.rstrip(").,") for url in DOWNLOAD_URL.findall(segment)]
                downloads = [url for url in urls if not CHECKSUM_ASSET.search(url)]
                if urls and not downloads:
                    continue  # A checksum sidecar alone installs nothing.
                target = output_path(segment, downloads)
                if not downloads:
                    errors.append(
                        f"{name}: download URL is not a literal address, so its "
                        "stored checksum check cannot be proven"
                    )
                    continue
                if target is None:
                    errors.append(f"{name}: release download has no -o or --output path")
                    continue
                verified = False
                reported = False
                missing: list[str] = []
                for later in range(position + 1, len(pipelines)):
                    later_operator, later_pipeline = pipelines[later]
                    if not references_output(later_pipeline, target):
                        continue
                    ok, undeclared, attempted = is_verification(later_pipeline, target, stored)
                    missing = undeclared or missing
                    if attempted and not ok:
                        break
                    if ok:
                        # ``|| true`` after the check, or running the check
                        # only when something else failed, ignores a mismatch.
                        ignored = later_operator == "||" or (
                            later + 1 < len(pipelines) and pipelines[later + 1][0] == "||"
                        )
                        if ignored:
                            errors.append(
                                f"{name}: checksum check for {target} can be ignored "
                                "with ||, so a mismatch would not fail the step"
                            )
                            reported = True
                        verified = not ignored
                        break
                    later_segments = split_pipe(later_pipeline)
                    if (
                        len(later_segments) == 1
                        and command_word(later_segments[0]) in INFORMATIONAL
                        and not re.search(r">>?\s*\S*" + re.escape(target.strip("\"'")), later_pipeline)
                    ):
                        continue  # Printing or stat-ing the file is not using it.
                    errors.append(
                        f"{name}: download output {target} is used before its own "
                        "stored checksum check"
                    )
                    reported = True
                    break
                if not verified and not reported:
                    if missing:
                        errors.append(
                            f"{name}: checksum variable is not stored as a 64-character SHA-256: "
                            + ", ".join(missing)
                        )
                    else:
                        errors.append(
                            f"{name}: release download output {target} needs its own "
                            "stored checksum check"
                        )

    for line in text.splitlines():
        if STEP_START.match(line):
            inspect(step_lines, step_name)
            step_lines = [line]
            step_name = line.strip()[2:]
        else:
            step_lines.append(line)
    inspect(step_lines, step_name)
    return errors


def main() -> int:
    errors = check_workflow(WORKFLOW.read_text(encoding="utf-8"))
    if errors:
        print("\n".join(errors))
        return 1
    print("No curl/wget download in checks.yml without a stored SHA-256 checksum check before use was found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
