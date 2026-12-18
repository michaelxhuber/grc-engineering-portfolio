from __future__ import annotations

import argparse
from pathlib import Path

from grc_common import DATASETS, REPORTS, markdown_table, parse_int, read_csv, status_label, write_csv, write_markdown


REQUIRED = ["risk_id", "title", "asset", "likelihood", "impact", "control_strength", "owner", "treatment", "status"]


def score_risks(input_path: Path) -> list[dict]:
    rows = read_csv(input_path, REQUIRED)
    scored = []
    for row in rows:
        likelihood = parse_int(row["likelihood"])
        impact = parse_int(row["impact"])
        control_strength = parse_int(row["control_strength"])
        inherent = likelihood * impact
        residual = max(1, inherent - control_strength)
        scored.append(
            {
                **row,
                "inherent_score": inherent,
                "residual_score": residual,
                "rating": status_label(residual),
            }
        )
    return sorted(scored, key=lambda item: int(item["residual_score"]), reverse=True)


def build_report(input_path: Path, output_path: Path, csv_output: Path | None = None) -> dict:
    scored = score_risks(input_path)
    high = [row for row in scored if row["rating"] in {"Critical", "High"}]
    content = f"""# Risk Register Scoring Report

## Summary

- Risks scored: {len(scored)}
- Critical or high residual risks: {len(high)}

## Ranked Risks

{markdown_table(scored, ["risk_id", "rating", "residual_score", "owner", "treatment", "title"])}
"""
    write_markdown(output_path, content)
    if csv_output:
        write_csv(
            csv_output,
            scored,
            [
                "risk_id",
                "title",
                "asset",
                "likelihood",
                "impact",
                "control_strength",
                "inherent_score",
                "residual_score",
                "rating",
                "owner",
                "treatment",
                "status",
            ],
        )
    return {"risks": len(scored), "high": len(high), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Score and rank GRC risks.")
    parser.add_argument("input", nargs="?", default=str(DATASETS / "risk_register.csv"))
    parser.add_argument("--output", default=str(REPORTS / "week-06-risk-scoring.md"))
    parser.add_argument("--csv-output", default=str(REPORTS / "week-06-risk-scoring.csv"))
    args = parser.parse_args()
    result = build_report(Path(args.input), Path(args.output), Path(args.csv_output))
    print(f"Created {result['output']} with {result['high']} high or critical risks.")


if __name__ == "__main__":
    main()
