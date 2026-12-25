# Configure the collector

The collector reads every system-specific value from an environment variable. A check that lacks its settings or tools fails. [One test](../tools/test_collector_docs.py) compares the tables below with the code.

## Before you start

- **Python 3.10 or newer** on Linux, with no other packages. The version is tested in CI.
- **A Debian-based system with systemd.** A.8.7 and A.8.8 use `dpkg` and `apt`.
- **GitHub CLI (`gh`)**, signed in with read access to the repositories you name.
- **An unprivileged user of its own**, outside `sudo`, `docker` and similar groups.

Run it once with `--check`. This prints the result and writes nothing.

```bash
export ISMS_CHANGE_REPO=example-org/example-config
export ISMS_CONFIG_REPO=example-org/example-config
export ISMS_DLP_REPOS=example-org/example-config:ci.yml:secret-scan
export ISMS_BACKUP_UNIT=backup.service
setpriv --no-new-privs python3 collect.py --check
```

A number has no unit, so write `24` and not `24h`. A wrong number stops the run and names the setting, because a guess could turn a failed check into a passed one. A name that looks like a misspelled setting is ignored, and the collector says so.

As a systemd service, set `NoNewPrivileges=yes` and `User=`, and pass the settings through `EnvironmentFile=`. A timer decides how often it runs. A.8.15, A.8.16 and A.8.17 have a freshness window of one hour, so their last result says little after that.

The exit code of `collect.py` is `0` if it wrote all files, also if checks failed. Any other exit code means that the run itself didn't work, for example because the disk is full or a setting is wrong. To get an alarm for failed checks, read `status` in `evidence-register.json`.

The output names weaknesses of the system. By default, every account of the computer can read new files, so set `UMask=0027` in the service, or run `umask 027` before a manual run.

## What each check needs

| Control | Needs |
|---|---|
| A.8.32 | `ISMS_CHANGE_REPO` and a second person with write access who approves each pull request. GitHub answers the question about a reviewer's access only if the token has `Metadata: Read` and belongs to an account with push access to `ISMS_CHANGE_REPO`. Otherwise it returns HTTP 403, and the check fails. GitHub doesn't let authors approve their own pull requests, so a project with one maintainer can't get that approval. Such a project can set `ISMS_CHANGE_OWNER_MERGE` to the maintainer's login and document it as a compensating control: a pull request without an approval then counts only if that account merged it after every check on its final commit had passed. That proves less than an independent review, so record the deviation and its review date. Fine-grained personal access tokens cannot grant Checks read access; when `/check-runs` returns HTTP 403 for a fine-grained token, the collector falls back to Actions workflow runs and Commit Statuses (grant `Actions: Read` and `Commit statuses: Read`). |
| A.8.29 | `ISMS_CHANGE_REPO` or `ISMS_TEST_REPO`, with a GitHub Actions workflow that contains the job `ISMS_TEST_JOB` |
| A.8.4 | `ISMS_ACCESS_REQUIRED_CHECKS`, `ISMS_ACCESS_STAMP`, and `ISMS_CHANGE_REPO` or `ISMS_ACCESS_REPO`. The repository needs a ruleset for `main`. |
| A.8.12 | `ISMS_DLP_REPOS`, or `ISMS_LEAK_GATE` together with a local checkout |
| A.8.20 | Tailscale with at least one Serve endpoint, `ss`, and UFW with a default inbound policy of deny or reject. Other firewalls and VPNs aren't supported. |
| A.8.24 | Tailscale with at least one Serve endpoint. The check connects to each one. |
| A.8.9 | `ISMS_CONFIG_REPO` with a CI workflow and your unit files in the repository |
| A.8.16 | `ISMS_SYNC_METRICS`, or `ISMS_BRIDGE_LOG` with `ISMS_BRIDGE_UNIT` |
| A.8.13 | One of `ISMS_BACKUP_STAMP`, `ISMS_BACKUP_UNIT` or `ISMS_BACKUP_DIR`. `ISMS_RESTORE_STAMP` adds the restore drill. |
| A.8.2 | The no-new-privileges flag, a user without administrator groups, and `ISMS_ROOT_ACCESS_STAMP` |
| A.8.18 | `ISMS_ROOT_ACCESS_STAMP` |
| A.8.19 | `ISMS_SOFTWARE_STAMP` |
| A.8.15 | systemd-journald and the same source as A.8.16 |
| A.8.5 | A readable `sshd_config`, or `ISMS_SSHD_STAMP` |
| A.8.8 | `unattended-upgrades`, `apt`, and access to the OSV service if npm is installed |
| A.8.17 | `timedatectl` with NTP turned on |
| A.8.6 | Nothing. The forecast needs a permanent `ISMS_STATE` folder and runs on at least 7 days within the last 30. |
| A.8.7 | `dpkg` and `find` |
| A.5.28, A.5.33 | A permanent `ISMS_STATE` folder that only its owner can write to, and a run at least every 48 hours. `ISMS_COPY_STAMP` adds the outside copy to A.5.28. |
| A.5.7 | Debian or Ubuntu, and access to `www.cisa.gov` and the OSV service. A host with an installed kernel takes up to a minute. |
| A.5.36 | `ISMS_HISTORY=1` and a permanent `ISMS_STATE` folder |
| A.5.30 | `ISMS_RESTORE_STAMP` and `ISMS_RESTORE_TARGET_MINUTES` |
| A.8.21 | Tailscale with at least one Serve endpoint, and an OpenSSL that can still use TLS 1.0 and 1.1 |

## Settings

### Output

| Setting | Default | Meaning |
|---|---|---|
| `ISMS_OUT` | the collector's folder | Folder for the register, dashboard and Markdown page |
| `ISMS_STATE` | same as `ISMS_OUT` | Folder for history and caches. Keep it outside a synced folder. |
| `ISMS_RECORDS_KEEP_DAYS` | `1095` | Retention period of the stored registers (A.5.28, A.5.33) |
| `ISMS_RECORDS_MAX_GAP_HOURS` | `48` | Longest time between two of them, and highest age of the newest one |
| `ISMS_HISTORY` | `1` | `1` adds a line per run to `history.log`, which A.5.36 needs |
| `ISMS_OPEN_MAX_DAYS` | `14` | A.5.36 fails if a check hasn't passed for longer |
| `ISMS_OSCAL` | `1` | `1` writes the OSCAL document |
| `ISMS_SBOM` | `1` | `1` writes the CycloneDX 1.6 SBOM (`sbom.cdx.json`) |
| `ISMS_REGISTER_HISTORY` | `12` | Runs shown on the Markdown page |
| `ISMS_TREND_DAYS` | `7` | Days shown in the trend |
| `ISMS_REGISTER_TOPICS` | `[]` | YAML value for the page's `topics` field |

### Outside copy (A.5.28)

`evidence_copy.py` reads `ISMS_STATE` and all settings below except the first two, which belong to the collector. Set the timestamps, the bucket or both. Pass the secret through a file that only root can read, such as an `EnvironmentFile=`, and don't give it to the collector.

| Setting | Default | Meaning |
|---|---|---|
| `ISMS_COPY_STAMP` | not set | Result of the last run, written by `evidence_copy.py --stamp` |
| `ISMS_COPY_MAX_HOURS` | `48` | Highest age of that result |
| `ISMS_TIMESTAMP_URLS` | not set | Comma-separated addresses of timestamp services (RFC 3161) |
| `ISMS_TIMESTAMP_ROOTS` | not set | PEM file with the root certificates of these services. No other root counts. |
| `ISMS_COPY_ENDPOINT` | not set | Address of the S3-compatible storage, with `https` |
| `ISMS_COPY_BUCKET` | not set | Bucket with a lock for the retention period, used for nothing else |
| `ISMS_COPY_KEY_ID` | not set | Access key with read and write rights for objects in this bucket only |
| `ISMS_COPY_SECRET` | not set | Its secret |
| `ISMS_COPY_REGION` | `auto` | Region in the signature of the requests |

### Repositories (A.8.32, A.8.29, A.8.4, A.8.12, A.8.9)

| Setting | Default | Meaning |
|---|---|---|
| `ISMS_CHANGE_REPO` | not set | GitHub `owner/name` whose changes A.8.32 reviews |
| `ISMS_CI_WORKFLOW` | `ci.yml` | Workflow file of that repository |
| `ISMS_CHANGE_OWNER_MERGE` | not set | GitHub login of a sole maintainer. A.8.32 accepts a pull request without an independent approval if this account merged it after every check on its final commit passed. Falls back to Actions workflow runs and Commit Statuses when a fine-grained PAT receives HTTP 403 on `/check-runs`. Use it only as a documented compensating control. |
| `ISMS_MERGE_AUDIT_JOB` | `merge-audit` | Job whose failure also fails A.8.32. Set it to an empty string to turn this off. |
| `ISMS_TEST_REPO` | not set | Repository for A.8.29, if not `ISMS_CHANGE_REPO` |
| `ISMS_TEST_WORKFLOW` | not set | Workflow for A.8.29, if not `ISMS_CI_WORKFLOW` |
| `ISMS_TEST_JOB` | `tests` | Job that must have passed. An empty string accepts any green run. |
| `ISMS_ACCESS_REPO` | not set | Repository for A.8.4, if not `ISMS_CHANGE_REPO` |
| `ISMS_ACCESS_REQUIRED_CHECKS` | not set | Comma-separated names of the checks that `main` must require |
| `ISMS_ACCESS_STAMP` | not set | Result of the owner's access review, written by `access_review.py` |
| `ISMS_ACCESS_STAMP_MAX_DAYS` | `92` | Highest age of that review |
| `ISMS_CONFIG_REPO` | not set | Repository with the server configuration, for A.8.9 |
| `ISMS_UNIT_DIR` | `/etc/systemd/system` | Folder with the units added on this host |
| `ISMS_DLP_REPOS` | not set | Comma-separated `owner/name:workflow[:job]` entries with secret scans |
| `ISMS_DLP_MAX_HOURS` | `36` | Highest age of those scans |
| `ISMS_LEAK_GATE` | not set | Local scanner that accepts `--full <dir>`, used without `ISMS_DLP_REPOS` |
| `ISMS_GIT_DIR` | not set | Git directory of the local checkout |
| `ISMS_WORK_TREE` | not set | Its work tree, if it is separate |

### Sync service and logs (A.8.16, A.8.15)

| Setting | Default | Meaning |
|---|---|---|
| `ISMS_SYNC_METRICS` | not set | Prometheus textfile with the sync metrics |
| `ISMS_SYNC_METRIC_PREFIX` | `sync_client_` | Prefix of the metric names |
| `ISMS_SYNC_METRICS_MAX_MINUTES` | `10` | Highest age of the metrics |
| `ISMS_SYNC_MAX_STALE_MINUTES` | `15` | Highest age of the last sync |
| `ISMS_SYNC_UNIT` | not set | Unit that must also be active |
| `ISMS_BRIDGE_LOG` | `.sync-bridge.log` in the home folder | Log file, used without `ISMS_SYNC_METRICS` |
| `ISMS_BRIDGE_UNIT` | `sync-bridge.service` | Unit that writes this log |
| `ISMS_JOURNAL_UNIT` | `systemd-journald.service` | Journal service that must be active |

### Backup (A.8.13, A.5.30)

| Setting | Default | Meaning |
|---|---|---|
| `ISMS_BACKUP_STAMP` | not set | JSON file that the backup job writes: `{"ok": true, "completed_at": "2026-01-15T04:00:00Z", "backend": "restic"}` |
| `ISMS_BACKUP_UNIT` | not set | systemd service of the backup job |
| `ISMS_BACKUP_TIMER` | not set | Its timer, which must be active |
| `ISMS_BACKUP_DIR` | not set | Folder with backup archives. This takes precedence over the stamp. Configured service and timer checks still apply. |
| `ISMS_BACKUP_GLOB` | `*.age` | File names of the archives |
| `ISMS_BACKUP_MAX_HOURS` | `36` | Highest age of the newest backup, also at the time of a restore drill |
| `ISMS_BACKUP_MIN_BYTES` | `1048576` | Smallest plausible archive |
| `ISMS_RESTORE_STAMP` | not set | Result of the last restore drill, written by `restore_drill.py` on another machine |
| `ISMS_RESTORE_STAMP_MAX_DAYS` | `92` | Highest age of that drill |
| `ISMS_RESTORE_TARGET_MINUTES` | `0` | Longest acceptable time to restore the data (A.5.30). `0` means no target, and the check fails |

### Host (A.5.7, A.8.2, A.8.18, A.8.19, A.8.5, A.8.6, A.8.7, A.8.8, A.8.20)

| Setting | Default | Meaning |
|---|---|---|
| `ISMS_ROOT_ACCESS_STAMP` | not set | Result of the root access review, written by `root_access_review.py` |
| `ISMS_ROOT_ACCESS_STAMP_MAX_HOURS` | `26` | Highest age of that review |
| `ISMS_SOFTWARE_STAMP` | not set | Result of the software review, written by `software_review.py` |
| `ISMS_SOFTWARE_STAMP_MAX_HOURS` | `26` | Highest age of that review |
| `ISMS_SSHD_CONFIG` | `/etc/ssh/sshd_config` | SSH server configuration |
| `ISMS_SSHD_STAMP` | not set | Root-written SSH settings stamp. Include `schema` (1), `generated_at`, `ok`, `settings` from `sshd -T` and a `match_overrides` list of directives. Use `[]` only after checking for exceptions. |
| `ISMS_SSHD_STAMP_MAX_HOURS` | `2` | Highest age of that copy |
| `ISMS_PUBLIC_PORTS` | `22` | Comma-separated TCP ports that may listen beyond the VPN |
| `ISMS_UFW_CONF` | `/etc/ufw/ufw.conf` | UFW configuration |
| `ISMS_UFW_DEFAULT` | `/etc/default/ufw` | UFW default policies |
| `ISMS_APT_CONF_DIR` | `/etc/apt/apt.conf.d` | apt configuration |
| `ISMS_APT_STAMP` | `/var/lib/apt/periodic/unattended-upgrades-stamp` | Time of the last automatic update |
| `ISMS_APT_RUN_MAX_HOURS` | `26` | Highest age of that run |
| `ISMS_CAPACITY_MAX_USED_PERCENT` | `85` | Highest use of space and inodes on each disk file system |
| `ISMS_CAPACITY_MIN_DAYS` | `30` | A file system that will be full sooner fails A.8.6 |
| `ISMS_CAPACITY_MIN_MEMORY_PERCENT` | `10` | Lowest share of memory that programs can still get |
| `ISMS_REBOOT_FLAG` | `/var/run/reboot-required` | File that marks a pending restart |
| `ISMS_NPM_GLOBAL` | `1` | `1` checks global npm packages against OSV |
| `ISMS_NPM_PREFIXES` | not set | Comma-separated extra global npm prefixes (absolute paths) to scan in addition to the default global prefix. The software review for A.8.19 uses them too. |
| `ISMS_OSV_URL` | `https://api.osv.dev/v1/querybatch` | OSV service. It receives package names and versions. |
| `ISMS_KEV_URL` | `https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json` | CISA's catalogue of known exploited vulnerabilities (A.5.7) |
| `ISMS_KEV_MAX_DAYS` | `21` | Highest age of its newest release |
| `ISMS_VULN_IGNORE` | not set | Comma-separated vulnerability IDs that you accept, for A.8.8 and A.5.7. Append `@YYYY-MM-DD` (inclusive UTC date) to expire an acceptance automatically; expired, duplicate or malformed entries fail A.8.8. |
| `ISMS_DPKG_VERIFY_HOURS` | `24` | Hours before the package check runs again |
