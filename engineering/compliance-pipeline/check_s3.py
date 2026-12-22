"""Require a real Conftest decision for every S3 fixture and every policy."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

PIPELINE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPELINE / "oscal"))
from assess_iam import verdict  # noqa: E402

EMPTY_DENIALS = {
    "compliance.sc28_aws": "SC-28: Terraform plan JSON is missing configuration.root_module.resources (fail closed).",
    "compliance.ac3_aws": "AC-3: Terraform plan JSON is missing configuration.root_module.resources or planned_values.root_module.resources (fail closed).",
    "compliance.cm6_aws": "CM-6: Terraform plan JSON is missing planned_values.root_module.resources (fail closed).",
}
MISSING_ENCRYPTION = [
    f"SC-28: aws_s3_bucket.{bucket} has no matching aws_s3_bucket_server_side_encryption_configuration. Add one that references this bucket."
    for bucket in ("log", "primary")
]


def check(plan, namespace, expected):
    proc = subprocess.run(
        ["conftest", "test", "--policy", str(PIPELINE / "policies"), "--namespace", namespace,
         "--output", "json", plan.name],
        cwd=plan.parent, stdout=subprocess.PIPE, timeout=30,
    )
    denials = verdict(proc, plan.name, namespace)
    if sorted(denials) != sorted(expected):
        raise ValueError(f"{namespace} on {plan.name}: unexpected denials {denials!r}")
    print(f"{namespace} on {plan.name}: verified {len(denials)} denials")


def main():
    with TemporaryDirectory() as tmp:
        empty = Path(tmp) / "empty.json"
        empty.write_text("{}\n", encoding="utf-8")
        for namespace, reason in EMPTY_DENIALS.items():
            check(PIPELINE / "plan.json", namespace, [])
            check(PIPELINE / "evidence/plan-broken-sc28.json", namespace,
                  MISSING_ENCRYPTION if namespace == "compliance.sc28_aws" else [])
            check(empty, namespace, [reason])


if __name__ == "__main__":
    main()
