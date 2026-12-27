# Evidence collector and NIST OSCAL 1.2.2 generator (case study)

A standard-library Python collector that checks parts of 24 ISO/IEC 27001:2022 Annex A controls against a Linux host and writes machine-readable evidence, including NIST OSCAL 1.2.2 Assessment Results validated against NIST's official JSON Schema in CI.

All collector tests use fixtures. Running them requires no access to the systems being assessed.

The collector needs Linux and the Python version named in the [configuration guide](CONFIGURATION.md), which lists every setting and what each check needs. The [sample](sample/) shows its output for an invented host.

## How it works

1. **Collect (`collect.py`).** Each check returns pass or fail, a detail line, and the timestamp of its newest underlying evidence. A check that also reads something live, such as A.8.2, reports the time of the run, as long as its review isn't too old.
2. **Judge freshness.** Each control has a freshness window. Evidence older than the window becomes stale, even if the check last passed. Evidence dated more than 15 minutes in the future fails, because the clock or the file time must be wrong. Collection errors fail closed as fail, never as skipped.
3. **Emit NIST OSCAL 1.2.2 (`oscal.py`).** Translates the register into a schema-conformant OSCAL 1.2.2 `assessment-results` document with deterministic UUIDv5 identifiers, Annex A control mappings, assessment methods (`EXAMINE` / `TEST`), and a SHA-256 back-matter hash binding the OSCAL document to the source register.
4. **Emit CycloneDX 1.6 SBOM (`sbom.py`).** Produces a deterministic `sbom.cdx.json` inventory of Debian packages with files on disk (`dpkg-query`, including held and half-configured packages while excluding `not-installed` and `config-files` entries) and global npm packages across the default and configured `ISMS_NPM_PREFIXES` prefixes, bound by SHA-256 to `evidence-register.json` without writing hostnames or paths.
5. **Render offline dashboard (`dashboard.py`).** Generates a self-contained HTML dashboard using design-system tokens (`design_tokens.py`, no hardcoded hex colors, 12 px minimum font size) plus a Markdown status page with a 7-day trend (`history.log`).

## What it checks

A check tests one part of a control. A pass doesn't show that the whole control is effective. The Markdown page and the dashboard count passed checks, not controls. Each OSCAL finding names the tested part, for example `A.8.24.tls-certificates`, and has the property `coverage: partial`. A person decides whether a control is effective.

| Control | Question checked |
|---|---|
| `A.8.32` Change management | Does each first-parent commit on `main` match a merged PR with an independent approval of its final head by someone with write access? |
| `A.8.29` Security testing | Did the configured test job succeed in every completed, non-cancelled run of the selected workflow on `main` over the last 7 days? |
| `A.8.4` Access to source code | Do active rules protect `main`, and did the owner's last access review find only approved access? |
| `A.8.12` Data leakage prevention | Are tracked files and CI secret-scan runs free of secrets, hostnames, IPs, paths, or private emails? |
| `A.8.20` Networks security | Does the UFW configuration enable a deny-by-default inbound policy, with only allowed public TCP listeners and no public Funnel, also none that somebody started for a short time? |
| `A.8.24` Use of cryptography | Do served TLS certificates verify and remain valid for at least 14 days? |
| `A.8.9` Configuration management | Did each reported workflow succeed on the current `main` commit of the configuration repo, and does the repository hold a unit file with the same name for each locally added systemd unit? |
| `A.8.16` Monitoring activities | Is the sync service running, logging, and succeeding within its freshness window? |
| `A.8.13` Information backup | Did the backup job report success recently, or is the newest local archive fresh, large enough and in age format? If a restore drill is set up, did the last one find usable data? |
| `A.8.2` Privileged access rights | Does the collector process run without special rights, and did the last review find only approved ways to become root? |
| `A.8.18` Privileged utility programs | Did the last review find only approved `sudo` rights? |
| `A.8.19` Installation of software | Did the last review find only approved software and package sources? |
| `A.8.15` Logging | Are operational logs and journald heartbeats actively written? |
| `A.8.5` Secure authentication | Does effective `sshd` configuration prohibit password login? |
| `A.8.8` Technical vulnerabilities | Are unattended security updates current, and are global tooling packages checked against OSV? |
| `A.8.6` Capacity management | Do disk space, inodes and memory stay within their limits, and will no disk be full within 30 days? |
| `A.8.17` Clock synchronisation | Is NTP enabled and synchronized? |
| `A.8.7` Protection against malware | Do the files that the collector may read match their packages, and does a package own each set-ID file it can find? |
| `A.5.28` Collection of evidence | Do the stored registers still match their hashes, and is the index of them unbroken? |
| `A.5.33` Protection of records | Are the stored registers complete for the retention period, without recent gaps and write-protected? |
| `A.5.7` Threat intelligence | Does an installed package have a vulnerability that attackers are known to use? |
| `A.5.36` Compliance with policies | Which policies have a check that doesn't pass, and has one been open for more than 14 days? |
| `A.5.30` ICT readiness | Did the last restore drill bring the data back within the target time? |
| `A.8.21` Network services | Do the served TLS endpoints refuse TLS 1.0 and 1.1? |

## What counts as evidence

**Change management (A.8.32).** Set `ISMS_CHANGE_REPO=owner/repository` and authenticate the GitHub CLI (`gh`) with read access to commits, pull requests and reviews. The collector walks the last 30 days of first-parent history on `main`. Each commit must match exactly one merged PR by repository, base branch and merge SHA. This includes squash merges. A commit title or local checkout alone cannot verify a PR. An approval counts only if the reviewer has write access when the collector runs, because anybody can approve a pull request in a public repository. If a reviewer loses that access, their approvals of the last 30 days stop counting. GitHub answers the question about a reviewer's access only if the token has `Metadata: Read` and belongs to an account with push access to `ISMS_CHANGE_REPO`. Otherwise it returns HTTP 403, and the check fails. Commits without a unique match fail, including intermediate commits from a multi-commit rebase that GitHub cannot match by merge SHA.

For each matched PR, a GitHub user other than the PR author must have approved the final head SHA by merge time. A dismissed approval or a later request for changes from that reviewer invalidates their approval. The result distinguishes unmatched commits from PRs lacking approval evidence. This verifies a recorded decision, without assessing review quality. Unavailable API data fails. With no change in 30 days there is nothing to assess, so the result is `stale`. A project with one maintainer cannot pass this check, because GitHub does not let authors approve their own pull requests.

The optional merge audit checks for failures of `ISMS_MERGE_AUDIT_JOB` (default `merge-audit`) in the runs of `ISMS_CI_WORKFLOW` (default `ci.yml`) on `main` within the same window. It requires Actions read access. Set `ISMS_MERGE_AUDIT_JOB` to an empty string to disable this additional check. Approval evidence remains required.

A project with one maintainer can't get an independent approval on GitHub. With `ISMS_CHANGE_OWNER_MERGE` set to the maintainer's login, a pull request without one still counts if that account merged it and the latest run of every check on its final commit had passed before the merge. A check already running at merge time must have finished successfully by then. Checks started afterward are excluded. At least one check must succeed. Neutral or skipped checks cannot establish success on their own. The detail line reports these pull requests separately, because a merge after green checks proves less than a second reviewer: it can't show who wrote the change. GitHub fine-grained personal access tokens cannot grant Checks read access and fail the check-runs endpoint with HTTP 403. When that happens, the collector falls back to GitHub Actions workflow runs and commit statuses for the final commit and notes this in the detail line; standalone third-party GitHub App check runs that do not publish via Actions or commit statuses cannot be verified through that fallback.

**Source code access (A.8.4).** The check has two parts, and each has its own time limit.

- **Every run:** the collector reads the rules that GitHub enforces on `main`. Pull requests and the checks named in `ISMS_ACCESS_REQUIRED_CHECKS` must be required, and force pushes and deletion must be blocked. The check reads rulesets, not classic branch protection. If GitHub offers no rulesets for the repository, for example for a private one on a free plan, the check fails.
- **Every quarter:** the owner runs [`access_review.py`](access_review.py). It compares collaborators, open invitations, deploy keys and the actors that may bypass the rules with an approved list. Reading them needs administration rights, which the collector shouldn't have. The collector gets only the result as a stamp with counts and no names. The review counts for 92 days by default. After that, the check is `stale` if everything else still passes.

```bash
python3 access_review.py --repo example-org/example-config --draft > approved-access.json
# Check each entry, remove what isn't justified, and set approved_on to today's date.
python3 access_review.py --repo example-org/example-config --approved approved-access.json --stamp access-review.json
```

Keep the approved list private, because it names people. It expires after 366 days. A change between two reviews stays unseen, and so do installed GitHub apps, access tokens and local clones. The check also can't tell whether a person still needs the access. The stamp isn't signed, so anyone who can write the file can forge a review.

**Root access (A.8.2 and A.8.18).** Only root can read every way to become root, and the collector must not run as root. A root timer therefore runs [`root_access_review.py`](root_access_review.py) once a day. The script compares the host with a list that you approved:

- accounts with user ID 0
- members of administrator groups, such as `sudo` and `docker`
- SSH keys that may log in as root, with their restrictions
- cron jobs and systemd timers that run as root or with root rights, with a fingerprint of their commands
- the `sudo` rights of every local account and the settings that apply to them, as `sudo` itself reports them. `sudo-rs` doesn't report the settings, so the script reads the `Defaults` lines from the sudoers files instead.

It also reports a key file, cron file or unit file that somebody other than root can change, directly or through one of its folders. The approved list and the folder of the stamp must meet the same rule, or the review fails.

```bash
sudo python3 root_access_review.py --draft > approved-root-access.json
# Check each entry, remove what isn't justified, and set approved_on to today's date.
sudo python3 root_access_review.py --approved approved-root-access.json --stamp root-access.json
```

If you run it as a systemd service, don't set `NoNewPrivileges=yes` there. `sudo` can refuse to run with it, and the review then fails.

Any difference fails A.8.2, and a difference in the `sudo` rights also fails A.8.18. The collector gets only a stamp with counts and no names. The stamp counts for 26 hours by default. After that, both checks are `stale` if everything else still passes. The approved list expires after 366 days. Keep it private, readable only by root, and keep a copy outside the host, because root can change both the list and the stamp.

If the review finds a difference, it prints the entry with account names and rules. In a systemd service that text goes to the journal, so only administrators should be able to read it.

The review doesn't see everything:

- **Other ways to start something as root:** `at` jobs, services without a timer, timers that aren't loaded, path and socket units, `udev` rules, package hooks, and boot scripts.
- **Other ways to gain root rights:** `polkit` rules, `doas`, `su` and PAM rules, the password of root, file capabilities, and groups that the script doesn't list as administrator groups.
- **Contents:** changes inside a script or program that a root job starts, including the scripts in folders such as `/etc/cron.daily`. A package update changes them too, so comparing them would lead to blind approvals.
- **SSH:** keys that apply only under a condition (`Match`). The review lists that setting, but doesn't read the keys.
- **Directory services:** accounts that exist only there.

It can't tell whether a right is justified or how somebody used it. For A.8.18 it covers only tools that need `sudo`.

**Installed software (A.8.19).** [`software_review.py`](software_review.py) compares what somebody chose to install with an approved list. It works like the root access review: a root timer runs it once a day, and the collector gets only a stamp with counts.

```bash
sudo python3 software_review.py --draft > approved-software.json
# Check each entry, remove what isn't justified, and set approved_on to today's date.
sudo python3 software_review.py --approved approved-software.json --stamp software.json
```

The list has four parts:

- packages that were installed on request, and whether a configured package source offers them
- the package sources with their options and keys, and `apt` settings that weaken or replace its signature checks
- global packages from npm and pip, snaps and Flatpak apps
- programs in `/usr/bin`, `/usr/sbin`, `/usr/games`, `/usr/local` and `/opt` that no package owns

It also reports a source, key, npm or pip package or unowned program that somebody other than root can change. The list has no versions, and it leaves out packages that came along as a dependency. Both change with normal updates, and comparing them would lead to blind approvals. A link is compared with its target as written, so a version number in the target counts.

The same rules apply as for the root access review: any difference fails A.8.19, the stamp counts for 26 hours, and the list expires after 366 days. Keep the list readable only by root, with a copy outside the host.

The review doesn't see everything:

- **Other places:** containers, virtual environments, home folders, `/srv`, Python modules and libraries that were copied by hand, and packages from other tools such as `gem`, `cargo` or `go`.
- **Contents:** a new version of a program that no package owns, and new files inside an approved folder in `/opt`. A.8.7 covers changed files of packages.
- **Hidden requests:** root can mark a package as a dependency, and then the review leaves it out.
- **Approval:** whether somebody tested the software or approved the change before the installation.

**CI runs (A.8.29 and A.8.9).** With a named test job, the collector asks GitHub for the jobs of each qualifying run, even if the workflow is green. For the configuration repository it reads the current `main` SHA first and checks that revision’s tree and latest run per workflow ID. An absent run list, an unfinished workflow or a potentially truncated list fails. GitHub’s list cannot show that a workflow which never started was expected to run.

**Sync client metrics (A.8.15, A.8.16).** Set `ISMS_SYNC_METRICS` to a Prometheus textfile with `sync_client_up`, `sync_client_restarts`, `sync_client_last_synced_timestamp_seconds` and `sync_client_metrics_last_run_timestamp_seconds`. If your exporter uses another prefix, set `ISMS_SYNC_METRIC_PREFIX` (default `sync_client_`). A missing metric under the configured prefix fails both checks.

**Host checks.** A.8.20 reads UFW configuration files and inspects listening sockets. Live firewall rules remain outside this check. For A.8.2, the collector judges its own process. It needs `NoNewPrivileges=yes` in the systemd unit, or `setpriv --no-new-privs python3 collect.py` in a shell. The collector does not probe `sudo`: with that flag set, `sudo` refuses even a user who may run everything. A.8.9 compares unit names. It does not compare file contents and does not see drop-in overrides. A.8.7 compares installed files with their packages and searches the root filesystem for set-ID files that no package owns. An unprivileged user cannot open every file and folder, so the detail line counts what was not checked because permission was denied. A pass says nothing about those files and folders. Missing files, files that are unreadable for another reason, other search errors and an empty search result fail the check. Changes to package configuration files are reported separately.

**Capacity (A.8.6).** The check reads the use of space and inodes for the root file system and for every mounted device or ZFS file system. It also reads the memory that programs can still get. It fails above 85% use or below 10% available memory. A disk that the collector can't reach is an error.

Each run stores the used bytes of the day. From at least 7 values over 14 days, the check calculates the average growth of up to 30 days and fails if a disk would be full in less than 30 days. Before that, the detail line says that there is no forecast yet, and only the limits count. A large one-time copy can cause a warning, and growth that started yesterday hardly shows. The check doesn't see network drives, processor load or short peaks between two runs.

The check only warns. If a script frees memory by itself, these rules keep it safe:

- **Measure the memory, not only the time.** A rule that ends idle sessions after some hours doesn't help if many short sessions fill the memory on the same day.
- **Act before the hard limit.** At a hard limit, the kernel may end active work together with idle work. A limit protects the host, not the service. An earlier step can end the longest idle process first.
- **Identify a process by its number and its start time.** The system uses numbers again. Leave a process alone if you can't identify it.
- **Without a measurement, keep the normal rule.** Log the error, and don't guess how much memory is free.

**Stored evidence (A.5.28 and A.5.33).** The first real run of each day (UTC) stores its register in `ISMS_STATE/records`. A line in `index.jsonl` holds the SHA-256 of the file, the time and the SHA-256 of the line before. If somebody changes a file, or changes, removes or adds a line in the middle, A.5.28 fails. If the newest records disappear, both checks become `stale`.

A.5.33 fails if a record from the retention period (3 years by default) is missing, if two records of the last 30 days are more than 48 hours apart, or if others can write to the files or their folders. An older gap can't be repaired and doesn't fail the check. The collector never deletes a record. After the retention period, you may delete the file, but not its line.

Both checks cover only the collector's own registers. They hold the results, not the data behind them, and the later runs of a day appear only in `history.log`. Somebody who can write to the folder, such as root, can rebuild the files and the index together. The outside copy below makes that visible. Without one, the detail line says so and shows the start of the newest link, which you can note on another system and compare. After real damage, both checks fail until a person has looked at it: move the folder away, keep it, and write down why. The next run then starts a new index.

**Known exploited vulnerabilities (A.5.7).** The check downloads CISA's catalogue of vulnerabilities that attackers already use. It then asks [OSV](https://osv.dev) which vulnerabilities affect the installed versions of all Debian or Ubuntu packages, and fails if one of them is in the catalogue. For some releases, OSV names only the security advisory, such as `DSA-5020-1`. The check then reads which vulnerabilities the advisory is about, and fails if it names none. Of several installed kernels, only the running one counts. You can accept a vulnerability until a date with `ISMS_VULN_IGNORE`.

When a vulnerability affects this host, the check looks up its CVSS base score and version (CVSS 3.1, 3.0 or 2.0) in OSV and shows them next to the package name, or reports `no CVSS score available`. CVSS measures the technical severity of a vulnerability in isolation; CISA's KEV catalogue records evidence that attackers are actively exploiting it in the wild. The CVSS score is informational only to speed up triage and never turns a known exploited vulnerability hit into a pass: a low-CVSS or unscored hit still fails the check, and an OSV lookup failure never hides a hit.

An answer without findings could also mean that nobody looked. The check therefore fails if the catalogue is cut off or more than 21 days old, if OSV leaves out an answer, or if OSV doesn't know the release of the host. The last case is tested with a very old version of `openssl`, which must have findings. The detail line shows how many packages were compared. The check doesn't see programs without a package, containers, or npm packages, which A.8.8 covers. OSV receives the names and versions of the packages, but no host name.

**Open checks by policy (A.5.36).** Each check belongs to a policy of the [template library](../isms-templates/). The detail line lists the policies with a check that doesn't pass, and for how many days. One failed check doesn't fail A.5.36 at once, because the check for its own control already does. A.5.36 fails if a check hasn't passed for more than 14 days, because nobody corrected it. A single pass in between starts the time again, but a run without a result for that check doesn't. Without a growing history (`ISMS_HISTORY=0`), A.5.36 fails. The times come from `history.log`, so somebody who can write to that file can change them.

**TLS versions (A.8.21).** The check connects to each TLS endpoint that Tailscale Serve offers: web services, forwarded ports with TLS, named services, and what somebody serves only while a command runs. A field in the settings of Tailscale Serve that the check doesn't know is an error. A normal connection must use TLS 1.2 or 1.3. Two more attempts allow only TLS 1.0 and only TLS 1.1, and the endpoint must answer each time that it doesn't support the version. A cut connection or an unclear answer fails the check. Many systems can't use the old versions any more, and then every service would seem to refuse them. The check therefore first makes a connection with each old version to itself, and fails if one of them doesn't work. It doesn't look at DNS, the VPN itself or endpoints that something else serves.

**Backups (A.8.13).** The check reads one of three sources: a status file that the backup job writes (`ISMS_BACKUP_STAMP`), the result of its systemd unit (`ISMS_BACKUP_UNIT`) or a folder of archives (`ISMS_BACKUP_DIR`). A configured unit must be loaded and a configured timer must be active. A service exit cannot renew an expired status file. The first two sources rely on what the job reports about itself. For a folder, the check reads the header of a `.age` file and states when it did not check the encryption of another format. The collector itself never decrypts, restores or looks for the off-site copy.

**Restore drill (A.8.13).** A backup job can report success for months while nobody could restore the data. [`restore_drill.py`](restore_drill.py) restores the newest [restic](https://restic.net) snapshot and checks that the data can be used. Run it about every three months on another machine, because the original one may be the thing you lose. It needs credentials that can only read the repository, and the repository password.

```bash
export RESTIC_REPOSITORY=s3:https://storage.example.com/example-backups
export RESTIC_PASSWORD_COMMAND="your-password-manager read example-backups"
python3 restore_drill.py --plan restore-plan.json --stamp restore-drill.json
```

The plan says what a good restore must contain. A `*` in a path matches any text. A table name may contain only ASCII letters, digits and underscores:

```json
{
  "schema": 1,
  "max_backup_age_hours": 36,
  "max_restore_bytes": 5000000000,
  "min_files": 1000,
  "files": ["/srv/notes/index.md"],
  "databases": [{"path": "*/app.sqlite3", "table": "orders", "min_rows": 100}]
}
```

The drill passes only if all of this is true:

- The newest snapshot is recent and comes from another machine.
- The data fits the size limit and the free disk space. The script checks this before it restores anything.
- `restic` confirms the contents of all restored files, and every file of the snapshot is there with its size.
- The named files aren't empty. Each SQLite database opens, passes its integrity check and has enough rows.
- The restored data is deleted again, also after an error or if you stop the drill.

Copy only the stamp to the collector and set `ISMS_RESTORE_STAMP`. It holds counts and times, no names. The drill counts for 92 days if its backup was no older than `ISMS_BACKUP_MAX_HOURS` at that time. It doesn't replace the limit of 36 hours for the daily backup. When only the drill is too old, the check is `stale`. Without the setting, A.8.13 judges only the backup job, and the detail line says that no drill is configured.

With `ISMS_RESTORE_TARGET_MINUTES` set, A.5.30 compares the measured time with your target. The measured time covers only the restore of the data. It doesn't prove a recovery time objective, because a full recovery also needs a new system. The drill can't tell whether everything important is in the backup. It compares machine names, so a renamed copy of the same machine would count as another one. A disk that ignores upper and lower case, as on most Macs, fails the drill if two different files in one folder have names that differ only in that. The drill also fails if `restic` can't restore something as a normal user. If the machine crashes during a drill, delete the folder `restore-drill-*` in the folder for temporary files yourself. The stamp isn't signed.

**No malware scanner, by design.** For a small, single-purpose Linux server, I judged that a signature scanner adds too little detection to justify running it. A.8.7 therefore checks program integrity and unexpected privileged files. This detects signs of tampering, not malware itself, and covers the control only in part. If you run a scanner or EDR, use its coverage and alert reports as your main evidence for A.8.7.

## How an auditor can check the result

**Which program wrote it?** The register and the OSCAL file name the commit of the collector, the program files that differ from it, and one SHA-256 over all program files. A program can't prove its own integrity, because a changed collector could write any hash. So compare the hash on another machine, in a fresh copy of the repository at that commit:

```bash
python3 collector_version.py --register evidence-register.json
```

`SAME` means that the register names exactly these program files. It doesn't prove that they wrote it: somebody with root rights could change the result and keep the hash. To see that, run the collector again yourself, or compare the stored evidence with the outside copy, as described below. If the collector runs from a copy without Git, the commit is unknown, but the hash still works. The hash covers every file next to the collector that Python could load, also packages in folders and compiled modules. It leaves out the compiled copies in `__pycache__`, because `collect.py` and `evidence_copy.py` don't use them when you start them as programs.

The register also names the computer and the time in UTC. Its field `settings` holds every limit and switch that applied, such as `ISMS_BACKUP_MAX_HOURS`. Settings with text can hold paths or names of systems, so the register leaves them out. The OSCAL file has no computer name.

**What about the last six months?** The latest result says nothing about a period. This command counts the stored results:

```bash
python3 evidence_records.py path/to/records --from 2026-01-01 --to 2026-06-30 --control A.8.13
```

It shows how often the check passed, failed or was stale, each day without a record, and each change of a limit, of the program files or of the computer in between. It also compares the first day with the last unchanged record before the period, and lists the limits of the last day. A check that passes only because of a looser limit is visible there. A day without a record, with a changed one or with invented data never counts as passed. If every record is invented, the report counts them, but it says at the top that it is only an example. The exit code is `0` if every day has an unchanged record, `1` if one is missing, changed or holds invented data, and `2` if the records can't be read.

**Could somebody have deleted the newest records?** A gap in the middle shows in the index. If somebody deletes the newest records together with their lines, the folder alone can't show it. The outside copy described below does.

**Did it look at everything?** "All 120 accounts are fine" says little if the system has 135. Each result therefore has three fields:

| Field | Meaning |
|---|---|
| `looked_at` | How many items the check looked at. It is empty if the check couldn't read its evidence. |
| `list_from` | Where the list of items comes from |
| `not_in_list` | What this list leaves out |

The numbers come from the system itself, so an item that the source doesn't know stays unseen. Compare the total with a second source where you have one. The [comparison of exported lists](../engineering/grc-labs/export-checks/README.md) does this with invented data, for example for devices that are missing from a list.

**Was a result changed later?** On the system itself, nobody can rule that out, because root can rewrite every file and every hash. [`evidence_copy.py`](evidence_copy.py) therefore runs after the collector and leaves proof in two places outside:

```mermaid
flowchart LR
  subgraph Host["Host (untrusted against root)"]
    C["collect.py (collector user)"] -->|"daily register + hash-chained index"| S["ISMS_STATE/records/"]
    S -->|"read-only"| CP["evidence_copy.py (separate copy user)"]
    CP -->|"status stamp + local timestamps/"| ST["ISMS_COPY_STAMP + timestamps/ (copy user; stamp read by A.5.28)"]
  end

  subgraph External["Independent off-host proofs"]
    TSA["RFC 3161 TSA (sees only index-line SHA-256)"]
    BUCKET["Locked storage bucket (records, index, timestamps)"]
  end

  CP -->|"index-line SHA-256 query"| TSA
  TSA -->|"signed .tsr"| CP
  CP -->|"compare existing, put new + test lock"| BUCKET

  subgraph Auditor["Auditor machine (offline, no network calls)"]
    V["evidence_proof.py"]
  end

  BUCKET -->|"out-of-band read-only download (--copy)"| V
  TSA -->|"independently fetched root certs (--roots)"| V
  S -.->|"optional host ISMS_STATE (--state)"| V
```

- **Timestamp:** an outside service signs the newest link of the index together with the date and time (RFC 3161). The link depends on all earlier records, so one timestamp covers them all. The service sees only this hash. Nobody can backdate a record afterwards, not even the owner of the system.
- **Locked copy:** each record, its index line and its timestamps go to storage that refuses to change or delete them for the retention period. Every run compares the whole copy with the system, and tests the lock by sending the oldest and the newest object of each kind again. A record that is missing before its retention period ends fails the run. The script never overwrites, repairs or deletes anything. Run it as a user of its own that can only read `ISMS_STATE`. Then the collector can neither read the storage key nor change the result. Set the lock of the folders `index` and `timestamps` without an end. Only `records` may have the retention period as its limit.

```bash
export ISMS_TIMESTAMP_URLS=https://freetsa.org/tsr
export ISMS_TIMESTAMP_ROOTS=/etc/example/timestamp-roots.pem
export ISMS_COPY_ENDPOINT=https://account-id.r2.cloudflarestorage.com
export ISMS_COPY_BUCKET=example-evidence   # and ISMS_COPY_KEY_ID and ISMS_COPY_SECRET
python3 evidence_copy.py --stamp /var/lib/example/evidence-copy.json
```

Set it up in this order:

1. **Install the program where only an administrator can change it.** A user of its own isn't enough. If the collector's account can change `evidence_copy.py` or a file that it imports, it can read the storage key at the next run. Copy the reviewed files of this folder to a folder in which only root can write, and check every folder above it too, because Python loads modules from the script's own folder first. Start them with `python3 -E -s`. Python then ignores `PYTHONPATH` and packages in the user's home folder.
2. **Compare the installed files with the reviewed version.** Store their checksums, and let a test fail if they differ. Otherwise the installed copy falls behind without a notice.
3. **Test the access as the user of the copy.** Open a record to see that it can read, and try to create a file in `ISMS_STATE` to see that it can't write. Don't rely on `test -r`: some versions of uutils coreutils, such as 0.10.0, ignore additional groups and report a readable file as unreadable.
4. **Make the first copy, then set `ISMS_COPY_STAMP`.** The other way round, A.5.28 fails until the first copy exists.

With `ISMS_COPY_STAMP` set, A.5.28 fails if the last run found a difference, if there was no timestamp from any service, or if the copy holds another index. An auditor shouldn't rely on that, because it is again the system's own answer. Instead, download the bucket with a key that can only read, get the root certificates from the timestamp services, and check both on another machine:

```bash
python3 evidence_proof.py --copy download --roots timestamp-roots.pem --state state-of-the-system
```

`LATE` means that a record got its first timestamp more than 48 hours after the time it claims, so it could have been written later. This is expected for records from before the first timestamp. `--since` names the first day that needs one in time.

`OLD COPY` means that nothing newer than 48 hours is in the copy. If you downloaded it on an earlier day, name that day with `--as-of`. With `--keep-days`, records older than the retention period may be missing in the copy and on the system. Without it, every record must be in both. Delete only the folder `records` then, because the later records can't be checked without the old index lines.

What stays open:

- **A wrong result from the start.** Somebody with root rights could change a result before it is copied. So repeat a few checks live.
- **The time between two copies.** Only the first register of each day is stored and copied.
- **The storage account.** With [Cloudflare R2 bucket locks](https://developers.cloudflare.com/r2/buckets/bucket-locks/), an account administrator can remove the lock. Changing a stored record afterwards still breaks its timestamp, but deleting the whole copy leaves only the system's version. The key on the system can't remove the lock.
- **The timestamp service.** You trust its clock and its key. Use two independent services if that matters to you. The check doesn't ask whether a certificate was revoked.

The lock test needs the answer that R2 gives for a locked object. A first run against a real R2 bucket on 26 December 2026 got that answer. Storage that keeps old versions instead, such as S3 Object Lock, fails it.

## Design choices

- **Fail closed.** Collection errors and missing evidence return `fail`. A successful check with expired evidence returns `stale`, and so do A.8.4, A.8.2, A.8.18 and A.8.19 when only their review is too old, A.8.13 and A.5.30 when only the restore drill is too old, A.8.32 and A.8.29 when nothing happened in their period, A.5.28 and A.5.33 before the first record, and A.5.36 before the second run. [One test](test_fail_closed.py) starts from a synthetic host on which all 24 checks pass, then breaks each command and removes each evidence file in turn. A host without `npm` may pass A.8.8, because it has no global npm packages to check.
- **Freshness over presence.** A pass expires automatically when its evidence ages past its freshness window.
- **Least privilege.** Runs as an unprivileged user reading explicit stamps and metrics, noting visibility limits in the detail line.
- **Configuration by environment.** Every path, repository, unit, and threshold uses an `ISMS_*` environment variable with generic defaults.
- **No host leaks in OSCAL.** Hostnames, IP addresses, and secrets are never written to `oscal-assessment-results.json`.

## Run tests and checks

```bash
python3 -B -m unittest discover -s . -p 'test_*.py' -v
python3 collect.py --check            # prints the result and writes nothing
python3 collect.py --check --oscal
python3 collect.py --check --sbom
python3 build_sample.py               # rebuilds sample/ after a change to the collector
python3 oscal.py --validate sample/oscal-assessment-results.json
python3 sbom.py --validate sample/sbom.cdx.json
```

[GitHub Actions](../.github/workflows/checks.yml) downloads the NIST OSCAL 1.2.2 Assessment Results JSON Schema and CycloneDX 1.6.2 JSON Schemas and checks their SHA-256 digests. `test_oscal.py` and `test_sbom.py` validate the synthetic collector results, the [sample](sample/) and the [MCP demo output](../engineering/mcp-policy-gate/README.md). Local schema validation requires `jsonschema`, `regex`, `OSCAL_SCHEMA_PATH` and `CYCLONEDX_SCHEMA_DIR`. Set `MCP_OSCAL_PATH` to include the demo output.
