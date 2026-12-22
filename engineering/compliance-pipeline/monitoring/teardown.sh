#!/usr/bin/env bash
# Capture Week 5 evidence, then destroy only this directory's Terraform.
# Do not destroy if findings capture failed, unless WEEK5_WAIVE_FINDINGS=1
# and WEEK5_WAIVE_REASON is set.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REGION="${AWS_REGION:-$(aws configure get region || true)}"  # exits 1 without a configured region
REGION="${REGION:-eu-central-1}"
EVIDENCE="${ROOT}/../evidence"
TRAIL_NAME="${WEEK5_TRAIL_NAME:-}"

mkdir -p "${EVIDENCE}"

if [[ -z "${TRAIL_NAME}" ]] && [[ -d "${ROOT}/.terraform" ]]; then
  TRAIL_NAME="$(terraform -chdir="${ROOT}" output -raw trail_name 2>/dev/null || true)"
fi

echo "1) Capture CloudTrail status"
if [[ -n "${TRAIL_NAME}" ]]; then
  aws cloudtrail get-trail-status --name "${TRAIL_NAME}" --region "${REGION}" \
    > "${EVIDENCE}/cloudtrail-status.json"
else
  echo "no trail name in state; skip get-trail-status" >&2
fi

echo "2) Capture Security Hub enabled standards"
aws securityhub get-enabled-standards --region "${REGION}" \
  > "${EVIDENCE}/securityhub-standards.json"

echo "3) Capture Security Hub findings (must be a non-empty array unless waived)"
aws securityhub get-findings --region "${REGION}" --max-results 50 \
  > "${EVIDENCE}/security-hub-findings.tmp.json"

if jq -e '.Findings | type == "array" and length > 0' \
  "${EVIDENCE}/security-hub-findings.tmp.json" >/dev/null; then
  mv "${EVIDENCE}/security-hub-findings.tmp.json" \
    "${EVIDENCE}/security-hub-findings.json"
else
  if [[ "${WEEK5_WAIVE_FINDINGS:-}" == "1" && -n "${WEEK5_WAIVE_REASON:-}" ]]; then
    printf '%s\n' "${WEEK5_WAIVE_REASON}" > "${EVIDENCE}/findings-waiver.txt"
    mv "${EVIDENCE}/security-hub-findings.tmp.json" \
      "${EVIDENCE}/security-hub-findings.json"
    echo "findings waived: ${WEEK5_WAIVE_REASON}" >&2
  else
    echo "findings capture failed or empty. Not destroying." >&2
    echo "Set WEEK5_WAIVE_FINDINGS=1 and WEEK5_WAIVE_REASON='...' to override." >&2
    exit 1
  fi
fi

echo "4) Review destroy plan (no auto-approve)"
terraform -chdir="${ROOT}" plan -destroy -out=tfplan-destroy
terraform -chdir="${ROOT}" show tfplan-destroy

if [[ "${WEEK5_DESTROY_APPROVE:-}" != "1" ]]; then
  echo "Destroy plan written to monitoring/tfplan-destroy." >&2
  echo "Re-run with WEEK5_DESTROY_APPROVE=1 after you review it." >&2
  exit 0
fi

terraform -chdir="${ROOT}" apply tfplan-destroy
echo "Destroy applied. Verify with terraform state list and AWS CLI."
