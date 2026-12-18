# AWS Security Hub Compliance Summary

## Summary

- Findings in input: 6
- Findings included in report: 5
- Failed findings: 3
- Actionable failed/warning/not-available findings: 4

## Compliance Status

| value | count |
| --- | --- |
| FAILED | 3 |
| PASSED | 1 |
| WARNING | 1 |

## Severity

| value | count |
| --- | --- |
| CRITICAL | 1 |
| HIGH | 2 |
| LOW | 1 |
| MEDIUM | 1 |

## Account Rollup

| account_id | findings | failed | warning | passed | critical | high |
| --- | --- | --- | --- | --- | --- | --- |
| 111122223333 | 4 | 2 | 1 | 1 | 1 | 1 |
| 444455556666 | 1 | 1 | 0 | 0 | 0 | 1 |

## Priority Findings

| account_id | region | control_id | severity | compliance_status | workflow_status | resource_type | resource_id |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 111122223333 | us-east-1 | IAM.6 | CRITICAL | FAILED | NOTIFIED | AwsAccount | AWS::::Account:111122223333 |
| 111122223333 | us-east-1 | S3.8 | HIGH | FAILED | NEW | AwsS3Bucket | arn:aws:s3:::customer-data-prod |
| 444455556666 | eu-central-1 | CloudTrail.1 | HIGH | FAILED | NEW | AwsCloudTrailTrail | arn:aws:cloudtrail:eu-central-1:444455556666:trail/local-only |
| 111122223333 | us-east-1 | EC2.2 | MEDIUM | WARNING | NEW | AwsEc2SecurityGroup | sg-0123456789abcdef0 |

## GRC Interpretation

- `Compliance.Status` tells you whether the resource passed the control check.
- `Workflow.Status` tells you the investigation/remediation state.
- `RecordState=ACTIVE` plus `Workflow.Status` other than `SUPPRESSED` is the practical filter for an actionable compliance report.
- The report is evidence triage, not remediation proof.
