# GitLab CI Gate

17-week GRC Engineering week 10. The pipeline runs unit tests for the IAM audit and the compliance reporter, then writes fixture reports as artifacts.

Finding FAIL rows do not fail the job. A broken test does.

This is not the club GitHub Actions gate. That pipeline is in [`../../compliance-pipeline/`](../../compliance-pipeline/README.md). This one is GitLab YAML over the two Python labs.

## Local run (no GitLab needed)

From the repository root:

```bash
engineering/grc-labs/gitlab-ci-gate/scripts/run-ci.sh
```

## GitLab

I have not run this pipeline on GitLab. GitHub Actions runs the same steps through `run-ci.sh`, and a [test](../../../tools/test_gitlab_paths.py) checks the paths in the pipeline. To try it on GitLab.com:

1. Import this repository as a GitLab project.
2. Settings → CI/CD → General pipelines → **CI/CD configuration file**: `engineering/grc-labs/gitlab-ci-gate/.gitlab-ci.yml`
3. Push. Open the pipeline. Download the `reports/ci` artifact.

Do not put live AWS credentials in GitLab CI variables for this gate. Fixture path only.

## Jobs

| Job | Stage | Fails when |
|---|---|---|
| `iam-audit-tests` | test | A unit test fails |
| `compliance-reporter-tests` | test | A unit test fails |
| `write-reports` | report | A report file is missing |

## Folder

```text
gitlab-ci-gate/
  .gitlab-ci.yml
  scripts/run-ci.sh
  scripts/check-reports.py
  reports/ci/     local output (gitignored)
```

## IAM-007 response demonstration

The IAM tests now verify ownership, fixed deadlines, overdue escalation, evidence freshness, closure, and recurrence. Each fixture pipeline run writes a response demonstration under `reports/ci/response/` alongside the existing reports.

This pipeline validates the demonstration. The [response CLI](../iam-audit/RESPONSE-WORKFLOW.md) separately returns 1 for unresolved IAM-007 cases and 2 for processing errors. These outcomes must block an operational response gate; they do not fail the intentional fixture scenario.
