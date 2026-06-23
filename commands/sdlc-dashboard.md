---
description: Render a metrics dashboard across the trailing N sprints (velocity, leakage, rework, capacity trends).
argument-hint: "[sprints:N, default sprints:6] [format: html,pdf]"
---

# /sdlc-dashboard

Build a trend dashboard, not a single-sprint report. Arguments: `$ARGUMENTS`
- arg 1 — `sprints:N` (default `sprints:6`).
- arg 2 — format, default `html,pdf`.

## Steps

1. Gather the trailing N sprints. Prefer existing snapshots in `reports/snapshots/`; fill gaps from Jira / `.sdlc/`.
2. Build the data JSON with multi-point `charts.velocity` and `charts.sp_by_seniority` series, plus latest-value `charts.gauges` for leakage / rework / capacity-on-bugs.
3. Render with `build_report.py` using `--period "sprints:N"`. Type is `dashboard`.
4. Present the HTML/PDF and call out trend direction per metric (improving / flat / worsening).
