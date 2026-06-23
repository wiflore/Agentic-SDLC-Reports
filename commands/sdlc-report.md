---
description: Generate an SDLC report (iteration, phase, executive, or dashboard) for a chosen period, output as md/html/pdf.
argument-hint: "[period: 7d|14d|30d|90d|sprints:N|custom:A..B] [type] [format: md,html,pdf]"
---

# /sdlc-report

Generate an SDLC report. Arguments (all optional): `$ARGUMENTS`
- arg 1 — **period**: `7d`, `14d` (one sprint), `30d` (month), `90d` (quarter), `sprints:N` (trailing N sprints), or `custom:YYYY-MM-DD..YYYY-MM-DD`. Default `14d`.
- arg 2 — **type**: `iteration` | `phase` | `executive` | `dashboard`. Default `iteration`.
- arg 3 — **format**: comma list of `md`, `html`, `pdf`. Default `md,html,pdf`.

## Steps

1. **Resolve options.** If the user gave no arguments, read `report-builder.md` in the plugin root and use the checked options there. Arguments override the file. If both are empty, ask once for period + type using the report-builder choices.

2. **Load metric definitions.** Read the relevant catalogs in `metrics/` for formulas and targets — especially `delivery-capacity-seniority-metrics-catalog.md` and `qa-delivery-effort-metrics-catalog.md`. Honor the ⚠ reconstructed-formula flags: surface them, don't silently trust.

3. **Pull data for the period.**
   - If a Jira/Atlassian tool is connected, query it for the period window (map `7d/30d/90d` to date ranges, `14d`/`sprints:N` to sprint boundaries). Compute the metrics per the catalog formulas, sliced by seniority band where the field exists.
   - Else if a `.sdlc/` tree exists, read from `.sdlc/planning/`, `.sdlc/quality/`, `.sdlc/testing/`.
   - Else ask the user to paste sprint data or point to a source.
   - Only compute metrics whose data is actually present. Leave HARD-to-capture metrics (Time in "Testing", QA time vs estimate, AI-vs-human) out unless the inputs exist.

4. **Write the data JSON** matching the schema in `examples/sample-sprint.json` (meta, charts, groups).

5. **Render.** Run the generator:
   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/build_report.py" \
     --data <data.json> --period "<period label>" \
     --out reports/snapshots --format <md,html,pdf>
   ```
   For `md`, also emit the markdown report using the SKILL.md templates. HTML/PDF come from the script (inline SVG charts + Graphviz lineage diagram).

6. **Present** the generated files and a 3-bullet summary (headline status, top movement, any ⚠ flags). Do not overwrite prior snapshots — the script writes a dated filename.

Requires `dot` (graphviz) and `wkhtmltopdf` on PATH for HTML/PDF. If missing, produce markdown and tell the user how to install them.
