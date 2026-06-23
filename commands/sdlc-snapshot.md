---
description: Take a dated, append-only SDLC snapshot for the current sprint (md+html+pdf) into reports/snapshots/.
argument-hint: "[sprint label, e.g. EMA Sprint 17] [period: default 14d]"
---

# /sdlc-snapshot

Produce a point-in-time snapshot for trend tracking. Arguments: `$ARGUMENTS`
- arg 1 — sprint label (free text, e.g. `EMA Sprint 17`).
- arg 2 — period, default `14d`.

## Steps

1. Default to an `iteration` report, format `md,html,pdf`, period from arg 2 (`14d`).
2. Follow `/sdlc-report` steps 2–5 to pull data and render.
3. Write to `reports/snapshots/<YYYY-MM-DD>_<slug>.{md,html,pdf}` via the generator's dated naming — never overwrite an existing snapshot.
4. If 2+ prior snapshots exist in `reports/snapshots/`, include the trailing velocity/leakage/rework trend in the charts so movement is visible.
5. Present the files and a one-line delta vs the previous snapshot.

Use this on a cadence (per sprint close, weekly, or monthly). For unattended runs, the same effect is achieved headless:
```bash
claude -p "/sdlc-snapshot EMA Sprint $(date +%V)"
```
