# Requirement-to-Control Mapping Report

## Summary

- Requirements reviewed: 4
- Control mappings: 5
- Requirements without mapped controls: 1

| requirement_id | framework | controls | coverage | owner |
| --- | --- | --- | --- | --- |
| REQ-AC-01 | SOC 2 CC6.1 | 3 | Mapped | IAM Team |
| REQ-LOG-01 | ISO 27001 A.8.15 | 1 | Mapped | Security Operations |
| REQ-SUP-01 | ISO 27001 A.5.19 | 1 | Mapped | Procurement |
| REQ-BCM-01 | ISO 22301 8.5 | 0 | Gap | BCMS Owner |

## REQ-AC-01 - SOC 2 CC6.1

Logical access is restricted to authorized users

| control_id | control_name | control_type | status | evidence | owner |
| --- | --- | --- | --- | --- | --- |
| AC-01 | Access control policy | Administrative | Implemented | Approved access control policy | Security Governance |
| AC-02 | Access provisioning workflow | Technical | Needs Review | Provisioning ticket sample | IAM Team |
| AC-03 | Quarterly privileged access review | Detective | Implemented | Q1 privileged access review | IAM Team |

## REQ-LOG-01 - ISO 27001 A.8.15

Logs are generated monitored and reviewed

| control_id | control_name | control_type | status | evidence | owner |
| --- | --- | --- | --- | --- | --- |
| LOG-01 | SIEM alert monitoring | Detective | Partially Implemented | SIEM alert export | Security Operations |

## REQ-SUP-01 - ISO 27001 A.5.19

Supplier relationships are managed for information security

| control_id | control_name | control_type | status | evidence | owner |
| --- | --- | --- | --- | --- | --- |
| SUP-01 | Supplier security review | Administrative | Needs Review | Supplier due diligence packet | Procurement |

## REQ-BCM-01 - ISO 22301 8.5

Business continuity procedures are exercised

_No records._
