#!/usr/bin/env bash
set -euo pipefail

project_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
terraform_dir="${project_dir}/terraform"
policy_dir="${project_dir}/policies/terraform"
evidence_dir="${project_dir}/evidence"
evidence_file="${evidence_dir}/terraform-policy-results.json"
tmp_dir="$(mktemp -d "${TMPDIR:-/tmp}/grc-policy-as-code.XXXXXX")"
compliant_summary="${tmp_dir}/compliant-summary.json"
negative_summary="${tmp_dir}/negative-summary.jsonl"

mkdir -p "${evidence_dir}"
printf '[]\n' > "${compliant_summary}"
: > "${negative_summary}"

overall_outcome="deny"
failure_stage="initialization"
failure_detail="The verification script ended before all checks completed."
plan_sha256=""

finalize() {
  local exit_code=$?
  set +e
  local generated_at
  generated_at="$(date -u +"%Y-%m-%dT%H:%M:%SZ")"
  jq -s \
    --arg generated_at "${generated_at}" \
    --arg outcome "${overall_outcome}" \
    --arg failure_stage "${failure_stage}" \
    --arg failure_detail "${failure_detail}" \
    --arg plan_sha256 "${plan_sha256}" \
    --slurpfile compliant "${compliant_summary}" \
    '{
      record_type: "synthetic-policy-evaluation",
      operational_evidence: false,
      generated_at: $generated_at,
      subject: "synthetic Terraform plan",
      outcome: $outcome,
      plan_sha256: (if $plan_sha256 == "" then null else $plan_sha256 end),
      failure: (
        if $outcome == "allow" then null
        else {stage: $failure_stage, detail: $failure_detail}
        end
      ),
      compliant_evaluation: $compliant[0],
      intentional_failures: .
    }' \
    "${negative_summary}" > "${evidence_file}"
  rm -rf "${tmp_dir}"
  trap - EXIT
  exit "${exit_code}"
}
trap finalize EXIT

failure_stage="terraform_format"
failure_detail="Terraform formatting validation failed."
terraform -chdir="${terraform_dir}" fmt -check -recursive

failure_stage="terraform_init"
failure_detail="Terraform provider initialization failed."
terraform -chdir="${terraform_dir}" init -backend=false -input=false -lockfile=readonly > "${tmp_dir}/terraform-init.log"

failure_stage="terraform_validate"
failure_detail="Terraform configuration validation failed."
terraform -chdir="${terraform_dir}" validate

failure_stage="rego_unit_tests"
failure_detail="One or more Terraform-plan Rego unit tests failed."
opa test "${policy_dir}" --fail-on-empty

export AWS_ACCESS_KEY_ID="synthetic-plan-only"
export AWS_SECRET_ACCESS_KEY="synthetic-plan-only"
export AWS_SESSION_TOKEN="synthetic-plan-only"
export AWS_EC2_METADATA_DISABLED="true"

plan_binary="${tmp_dir}/tfplan"
plan_json="${tmp_dir}/plan.json"

failure_stage="terraform_plan"
failure_detail="Synthetic Terraform plan generation failed. Plan output was not written to CI logs."
if ! terraform -chdir="${terraform_dir}" plan \
  -refresh=false \
  -input=false \
  -lock=false \
  -no-color \
  -out="${plan_binary}" > "${tmp_dir}/terraform-plan.log" 2>&1; then
  exit 1
fi

failure_stage="terraform_plan_json"
failure_detail="Terraform could not serialize the temporary plan to JSON."
terraform -chdir="${terraform_dir}" show -json "${plan_binary}" > "${plan_json}"
plan_sha256="$(shasum -a 256 "${plan_json}" | awk '{print $1}')"
echo "Synthetic Terraform plan generated; full plan output remains temporary."

run_conftest() {
  local input_file="$1"
  local output_file="$2"
  local namespace="${3:-}"
  local args=(test "${input_file}" --policy "${policy_dir}" --output json)
  if [[ -n "${namespace}" ]]; then
    args+=(--namespace "${namespace}")
  else
    args+=(--all-namespaces)
  fi

  set +e
  conftest "${args[@]}" > "${output_file}"
  local status=$?
  set -e
  return "${status}"
}

compliant_output="${tmp_dir}/compliant-conftest.json"
failure_stage="compliant_plan_evaluation"
failure_detail="The compliant synthetic Terraform plan was denied."
if ! run_conftest "${plan_json}" "${compliant_output}"; then
  jq 'map(del(.filename))' "${compliant_output}" > "${compliant_summary}"
  exit 1
fi
jq 'map(del(.filename))' "${compliant_output}" > "${compliant_summary}"

declare -a checks=(
  "encryption|compliance.sc28_aws|SC28_ENCRYPTION_REQUIRED|Add aws_s3_bucket_server_side_encryption_configuration referencing the bucket with AES256, aws:kms, or aws:kms:dsse."
  "public_access|compliance.ac3_aws|AC3_PUBLIC_ACCESS_BLOCK_REQUIRED|Reference the bucket from aws_s3_bucket_public_access_block and set all four public-access flags to true."
  "required_tags|compliance.cm6_aws|CM6_REQUIRED_TAGS_MISSING|Set non-empty Project, Environment, ManagedBy, and ComplianceScope values through provider default_tags or resource tags."
  "versioning|compliance.cm6_aws|CM6_VERSIONING_REQUIRED|Add aws_s3_bucket_versioning referencing the bucket with status set to Enabled."
)

for check in "${checks[@]}"; do
  IFS="|" read -r mutation namespace expected_code expected_remediation <<< "${check}"
  broken_plan="${tmp_dir}/${mutation}.json"
  broken_output="${tmp_dir}/${mutation}-conftest.json"

  case "${mutation}" in
    encryption)
      jq 'del(
        .configuration.root_module.resources[]
        | select(.type == "aws_s3_bucket_server_side_encryption_configuration" and .name == "primary")
      )' "${plan_json}" > "${broken_plan}"
      ;;
    public_access)
      jq '(
        .planned_values.root_module.resources[]
        | select(.address == "aws_s3_bucket_public_access_block.primary")
        | .values.block_public_policy
      ) = false' "${plan_json}" > "${broken_plan}"
      ;;
    required_tags)
      jq 'del(
        .planned_values.root_module.resources[]
        | select(.address == "aws_s3_bucket.primary")
        | .values.tags_all.ComplianceScope
      )' "${plan_json}" > "${broken_plan}"
      ;;
    versioning)
      jq '(
        .planned_values.root_module.resources[]
        | select(.address == "aws_s3_bucket_versioning.primary")
        | .values.versioning_configuration[0].status
      ) = "Suspended"' "${plan_json}" > "${broken_plan}"
      ;;
  esac

  failure_stage="${mutation}_negative_evaluation"
  failure_detail="The ${mutation} mutation did not produce its expected denial and remediation."
  if run_conftest "${broken_plan}" "${broken_output}" "${namespace}"; then
    jq -n \
      --arg mutation "${mutation}" \
      --arg namespace "${namespace}" \
      --arg expected_code "${expected_code}" \
      '{
        mutation: $mutation,
        expected_outcome: "deny",
        observed_outcome: "allow",
        namespace: $namespace,
        expected_reason_code: $expected_code,
        matched_violation: null
      }' >> "${negative_summary}"
    exit 1
  fi

  matched_violation="$(jq -c --arg code "${expected_code}" '
    [.. | objects | select(.metadata?.code? == $code) | {
      code: .metadata.code,
      control_id: .metadata.control_id,
      severity: .metadata.severity,
      resource: .metadata.resource,
      message: .msg,
      remediation: .metadata.remediation
    }] | first // null
  ' "${broken_output}")"

  jq -n \
    --arg mutation "${mutation}" \
    --arg namespace "${namespace}" \
    --arg expected_code "${expected_code}" \
    --argjson violation "${matched_violation}" \
    '{
      mutation: $mutation,
      expected_outcome: "deny",
      observed_outcome: "deny",
      namespace: $namespace,
      expected_reason_code: $expected_code,
      matched_violation: $violation
    }' >> "${negative_summary}"

  if [[ "${matched_violation}" == "null" ]]; then
    exit 1
  fi
  actual_remediation="$(jq -r '.remediation // ""' <<< "${matched_violation}")"
  if [[ "${actual_remediation}" != "${expected_remediation}" ]]; then
    failure_detail="The ${mutation} denial returned unexpected or missing remediation."
    exit 1
  fi
done

overall_outcome="allow"
failure_stage=""
failure_detail=""
echo "Foundation checks passed."
echo "Synthetic result record: ${evidence_file}"
