"""Run the IAM fixture pair offline and retain the evidence for each decision."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from iam_results import assessment_results

PIPELINE = Path(__file__).resolve().parents[1]
NAMESPACE = "compliance.iam_aws"
RESOURCE_DENIAL = "IAM: aws_iam_role_policy.report_reader grants Resource outside the approved scope"


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def verdict(proc, filename, namespace=NAMESPACE):
    """A missing rule, unreadable file or tool error cannot count as a denial."""
    rows = json.loads(proc.stdout)
    if not isinstance(rows, list) or len(rows) != 1 or not isinstance(rows[0], dict):
        raise ValueError(f"{filename}: expected one Conftest result")
    row = rows[0]
    if (row.get("filename") != filename or row.get("namespace") != namespace
            or any(row.get(k) for k in ("errors", "exceptions", "warnings", "skipped"))):
        raise ValueError(f"{filename}: unexpected Conftest result")
    failures = row.get("failures", [])
    successes = row.get("successes", 0)
    if not isinstance(failures, list) or type(successes) is not int or successes < 0:
        raise ValueError(f"{filename}: invalid Conftest counts")
    if not (successes or failures) or proc.returncode != int(bool(failures)):
        raise ValueError(f"{filename}: missing checks or inconsistent exit status")
    if any(not isinstance(f, dict) or not isinstance(f.get("msg"), str) or not f["msg"].strip()
           for f in failures):
        raise ValueError(f"{filename}: missing denial reason")
    return [failure["msg"] for failure in failures]


def evaluate(plan, policy):
    start = utc()
    proc = subprocess.run(
        ["conftest", "test", "--policy", policy.name, "--namespace", NAMESPACE,
         "--output", "json", plan.name],
        cwd=plan.parent, stdout=subprocess.PIPE, timeout=30,
    )
    denials = verdict(proc, plan.name)
    report = plan.with_suffix(".conftest.json")
    report.write_bytes(proc.stdout)
    return dict(plan=plan, report=report, denials=denials, start=start, end=utc())


def validate_schema(doc, schema):
    # The NIST patterns use Unicode character classes beyond Python's stdlib re.
    import jsonschema
    import regex

    def pattern(validator, expression, value, _schema):
        if isinstance(value, str) and not regex.search(expression, value):
            yield jsonschema.ValidationError(f"{value!r} does not match {expression!r}")

    validator = jsonschema.validators.extend(jsonschema.Draft7Validator, {"pattern": pattern})
    validator(json.loads(schema.read_bytes())).validate(doc)


def assess(out, schema):
    out.mkdir()  # A previous run must never masquerade as fresh evidence.
    policy = out / "iam_aws.rego"
    shutil.copyfile(PIPELINE / "policies" / policy.name, policy)
    runs = []
    for case, expected in (("scoped", []), ("wildcard", [RESOURCE_DENIAL])):
        plan = out / f"plan-iam-{case}.json"
        shutil.copyfile(PIPELINE / "evidence" / plan.name, plan)
        run = evaluate(plan, policy)
        if run["denials"] != expected:
            raise ValueError(f"{plan.name}: unexpected denial list {run['denials']!r}")
        runs.append(run)
        print(plan.name, " | ".join(run["denials"]) or "allowed")

    doc = assessment_results(runs, policy)
    if schema:
        validate_schema(doc, schema)
        print("IAM assessment passed OSCAL 1.2.2 schema validation")
    target = out / "oscal-assessment-results.json"
    target.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {target.name} with two plans and four partial findings")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="New directory to retain evidence (default: temporary)")
    parser.add_argument("--schema", type=Path, help="Validate against the NIST Assessment Results JSON schema")
    args = parser.parse_args()
    if args.out:
        assess(args.out, args.schema)
    else:
        with TemporaryDirectory() as tmp:
            assess(Path(tmp) / "iam", args.schema)
