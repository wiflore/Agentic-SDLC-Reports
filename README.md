# agentic-sdlc-reports

Claude Code **plugin** that generates SDLC reports — iteration, phase, executive,
and metrics dashboards — with seniority-based delivery/capacity metrics, a
selectable options file, and HTML + Graphviz + PDF output.

## Install

```bash
unzip agentic-sdlc-reports.zip
cd agentic-sdlc-reports
# local dev install:
claude --plugin-dir .
#   …or via the bundled marketplace:
#   /plugin marketplace add .
#   /plugin install agentic-sdlc-reports@agentic-sdlc-reports-dev
```

Requires `dot` (graphviz) and `wkhtmltopdf` on PATH for HTML/PDF:
`sudo apt-get install graphviz wkhtmltopdf` (or `brew install graphviz wkhtmltopdf`).

## Commands

| Command | What it does |
|---|---|
| `/sdlc-report [period] [type] [format]` | Main generator. Reads `report-builder.md` when run bare. |
| `/sdlc-snapshot [label] [period]` | Dated, append-only snapshot for trend tracking. |
| `/sdlc-dashboard [sprints:N] [format]` | Trend dashboard across trailing N sprints. |

### Period / frequency options

`7d` · `14d` (one sprint) · `30d` (month) · `90d` (quarter) · `sprints:N`
(trailing N) · `custom:YYYY-MM-DD..YYYY-MM-DD`

### Report types

`iteration` · `phase` · `executive` · `dashboard`

### Output formats

`md` (skill templates) · `html` (inline SVG charts + Graphviz lineage diagram) · `pdf` (from the HTML)

## Pick options without arguments

Edit `report-builder.md` and tick `[x]` for report type, period, metric groups,
seniority split, output formats, and data source. Running `/sdlc-report` with no
arguments uses those defaults; command-line arguments override them.

## Contents

```
agentic-sdlc-reports/
├── .claude-plugin/
│   ├── plugin.json            Plugin manifest.
│   └── marketplace.json       Local/GitHub install entry.
├── commands/                  Slash commands (/sdlc-report, /sdlc-snapshot, /sdlc-dashboard).
├── skills/sdlc-reports/SKILL.md   Core skill; report templates inline.
├── agents/                    metrics-analyst, project-manager, technical-writer.
├── metrics/                   7 metric catalogs (see metrics/README.md).
├── scripts/build_report.py    data JSON → HTML (SVG charts + Graphviz) → PDF.
├── examples/sample-sprint.json   Runnable sample data + JSON schema.
├── report-builder.md          Selectable options for bare /sdlc-report.
├── sessions/                  Request records (Metrics-Requested, Delivery-Capacity-Metrics).
├── LICENSE                    MIT (original framework license).
└── README.md
```

## Charts vs diagrams

Graphviz draws the **metric-lineage diagram** (how part-of-metrics roll up into
composites). The data **charts** — velocity bars, SP-by-seniority stacks, ratio
gauges — are inline SVG. Both live in one HTML document and flow into the PDF.

## Try it now (no Jira needed)

```bash
python3 scripts/build_report.py --data examples/sample-sprint.json \
  --period "14d (Sprint 17)" --out reports/snapshots --format html,pdf
```

## Metrics & caveats

Definitions and formulas are in `metrics/`. Formulas marked ⚠ in the
delivery-capacity catalog were reconstructed from images and await confirmation
(Capacity-on-Bugs % denominator, Defect Leakage % basis, Forecast SP basis).

## Provenance

Built on `jmagly/aiwg` `sdlc-complete` (commit `764dc02b`), MIT © 2024 Joe Magly.
Added catalogs and packaging from sessions `Metrics-Requested` and `Delivery-Capacity-Metrics`.
