# Logging and Monitoring Policy

- Type: policy
- Requirement: supporting
- PDCA phase: check
- Artefact ID: ART-4751C793

This policy sets how the organization records events in logs, protects the logs, and monitors systems and networks for anomalous behaviour.

## Framework mapping

- ISO 27002: 8.15, 8.16
- NIS2: Article 21(2)(b)
- PCI DSS: 10.2, 10.4
- SOC 2: CC2.1, CC7.2

## Template

### Introduction

This policy sets how the organization records events in logs, protects the logs, and monitors systems and networks for anomalous behaviour. Logs support the detection of incidents, investigations, and evidence. This policy does not name products.

### Objective

The objective of this policy is to make sure that the organization records the events that it needs and keeps the logs complete and protected. The organization also detects anomalous behaviour in time.

**Measure of achievement.** This objective is met when every indicator in the Monitoring Specification of [Logging Management](logging-management.md) is within its threshold for two consecutive measurement periods. An indicator outside its threshold is a deviation. A repeated or unremediated breach is raised as a nonconformity under the [Corrective Action Procedure](corrective-action-procedure.md).

### Scope

This policy applies to all systems, applications, network devices, and cloud services in the scope of the information security management system (ISMS). It applies to all personnel and service providers that operate or monitor them.

### Policy Requirements

#### Logging

1. Each system shall record the event types that [System Access Logs](system-access-logs.md) requires for its classification. Examples are authentication, use of privileges, changes to configurations and access rights, and access to sensitive data.
2. Each log entry shall include the user or system identity, the event type, the date and time, the source, and the result. It shall also identify the affected data, system component, resource, or service.
3. Systems that store, process, or transmit account data shall log each individual user access to account data. They shall also log all actions by administrators and all changes to the logging itself.
4. Logs shall be sent to the central log platform, as given in [Logging Management](logging-management.md).
5. System clocks shall be synchronised, as given in [Clock Synchronization Control](clock-synchronization-control.md), so that events from different sources can be correlated.

#### Protection and Retention of Logs

1. Logs shall be protected against unauthorised access, change, and deletion. Only authorised roles shall read logs. Administrators shall not be able to change or delete the logs of their own activities.
2. Logs shall be retained for at least the minimum period in [System Access Logs](system-access-logs.md) for the classification of the system. Each log category shall have a justified retention period and automatic expiry, as given in the [Monitoring Procedure](monitoring-procedure.md).
3. Logs of systems in the scope of PCI DSS shall be retained for at least 12 months. The last 3 months shall be immediately available for analysis.
4. Logs that contain personal data shall be protected and used only for their purpose, as given in the [Privacy Policy](privacy-policy.md).
5. Logs shall be deleted when their retention period ends and no legal hold applies, as given in the [Information Deletion Procedure](information-deletion-procedure.md).

#### Monitoring

1. Systems and networks shall be monitored for anomalous behaviour, as given in [Anomalous Activity Monitoring Control](anomalous-activity-monitoring-control.md) and the [Monitoring Procedure](monitoring-procedure.md).
2. Monitoring shall correlate events from several sources, including network traffic and threat intelligence.
3. Alert rules shall create an alert for each event that matches them. Each alert shall be triaged, investigated, and escalated within the response times for its severity in the [Monitoring Procedure](monitoring-procedure.md).
4. An alert that shows a possible information security incident shall be handled as given in the [Incident Management Policy](incident-management-policy.md).

#### Log Review

1. Security events and the logs of critical systems and of systems in the scope of PCI DSS shall be reviewed at least daily. Automated mechanisms shall perform this review.
2. The logs of other systems shall be reviewed at the frequency that a risk analysis sets.
3. Failures of logging or monitoring shall be detected, reported, and corrected without delay.
4. Findings from reviews shall be recorded and used to improve the logging and monitoring.

#### Roles & Responsibilities

| Role | Responsibilities |
|---|---|
| Chief Information Security Officer (CISO) | Approve this policy. Receive the monitoring reports. |
| ISMS Manager | Own and maintain this policy (Document Owner). |
| SOC Lead | Run the monitoring and the log review. Triage alerts. Escalate possible incidents. |
| IT Operations Manager | Configure logging on systems. Run the central log platform. Synchronise the clocks. |
| System Owner | Make sure that the system logs the required events and sends them to the central platform. |

#### Compliance & Exceptions

Compliance with this policy is mandatory. Each exception shall be documented, risk-assessed, and time-limited, and shall have compensating controls. The signers in [Risk Acceptance Criteria](risk-acceptance-criteria.md) for the risk level accept the residual risk of the exception. An exception shall not stop the logging of privileged activity.

### Monitoring and Review

The ISMS Manager owns this policy and reviews it at least annually. The ISMS Manager also reviews it after a significant change to the systems, the threats, or the applicable law. The CISO approves it.

The implementing control [Logging Management](logging-management.md) measures the effectiveness of this policy in its Monitoring Specification.

Each review shall judge whether this policy is still effective and whether it can be improved. The ISMS Manager shall record at least one improvement judgement in each review cycle, also when no nonconformity exists.

---
Licence: content CC BY 4.0, code MIT · Author: Michael Huber
