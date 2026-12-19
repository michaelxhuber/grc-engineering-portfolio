# Assurance Dashboard

17-week GRC Engineering week 9 snapshot HTML, plus week 12 refresh.

This dashboard runs as an independent lab. The ISMS site remains in the knowledge-vault repository. This repository does not build that site.

## Run

Week 9 rebuild from committed snapshots:

```bash
cd assurance-dashboard
python3 generate.py
open reports/demo/index.html
```

Week 12 refresh from reporter JSON and an optional response-gate fixture record:

```bash
python3 refresh.py \
  --report fixtures/reporter-2026-09-17.json \
  --responses fixtures/response-overdue.json \
  --as-of 2026-09-17T12:00:00+00:00 \
  --sla-hours 168
```

Week 13 loopback server:

```bash
python3 serve.py
open http://127.0.0.1:8765/
```

The server refuses any host other than `127.0.0.1`, `::1`, or `localhost`. `POST /refresh` rebuilds the HTML. `GET /health` returns the latest snapshot summary.

```bash
python3 -m unittest discover -s tests -v
```

Add a snapshot as `fixtures/snapshot-YYYY-MM-DD.json` in the same shape as `compliance-reporter` output, or let `refresh.py` write that file.

The response overlay lists runs whose `status` is `open` or `acknowledged`. A `closed` run writes no response row.

## Folder

```text
assurance-dashboard/
  generate.py
  refresh.py
  serve.py
  fixtures/snapshot-*.json
  fixtures/reporter-*.json
  fixtures/response-*.json
  reports/demo/index.html
  tests/
```
