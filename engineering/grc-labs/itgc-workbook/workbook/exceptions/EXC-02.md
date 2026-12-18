# EXC-02: The host forwards IPv4 packets

> Facts sheet for the documented risk acceptance. When pushed via `integrations/kaitosec_push.py`, these facts seed the finding task with the five audit write-up headings (Condition, Criteria, Cause, Effect, Management response and remediation).

| Field | Value |
|---|---|
| Control | ITGC-OPS-04 (secure configuration baseline) |
| Check | NET-01, CIS Ubuntu 26.04 v1.0.0 rec. 3.3.1.1 |
| Finding | F-02 in `workbook/findings-log.csv` |
| Evidence | `evidence/2026-12-13/sysctl-baseline.txt` (`net.ipv4.ip_forward = 1`), `evidence/2026-12-13/cis-check-result.json` |
| Expected | `net.ipv4.ip_forward = 0` |
| Actual | `net.ipv4.ip_forward = 1` at runtime |
| What was checked | No file in `/etc/sysctl.conf`, `/etc/sysctl.d/` or `/usr/lib/sysctl.d/` sets it. The Docker and Tailscale services both run on the host. Docker turns on forwarding at runtime by default. |
| Corroboration | Lynis 2026-12-14 (`evidence/2026-12-14/lynis-report.dat`, KRNL-6000 details) also reports `net.ipv4.conf.all.forwarding` = 1. |
| Risk acceptance | Approved 2026-12-06, expires 2027-06-05 (`evidence/risk-acceptances.json`). Covers CIS 3.3.1.1 to 3.3.1.3. Compensating controls on record: the firewall denies routed traffic by default, and inbound access is VPN-only. |
| Test result | EXCEPTION (not PASS) |
