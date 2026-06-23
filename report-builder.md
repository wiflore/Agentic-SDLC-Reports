# Report Builder Options

Edit this file to set defaults for `/sdlc-report` when run without arguments.
Tick `[x]` to select. Command-line arguments override these choices.

## 1. Report type  (pick one)

- [x] Iteration / sprint report
- [ ] Phase report
- [ ] Executive summary
- [ ] Metrics dashboard (trend across sprints)

## 2. Period / frequency  (pick one)

- [ ] Last 7 days            `7d`
- [x] Current sprint (14 days / 10 working days)   `14d`
- [ ] Last 30 days (month)   `30d`
- [ ] Last 90 days (quarter) `90d`
- [ ] Trailing N sprints     `sprints:6`
- [ ] Custom range           `custom:2026-06-01..2026-06-14`

## 3. Metric groups to include  (tick any)

- [x] Delivery — SP delivered, Avg SP/person, Avg Hours/SP
- [x] Hours velocity — Velocity, Velocity/Person, Velocity/Person/Day
- [x] Capacity & FTE — Total Capacity (Person), Capacity on Stories %, on Bugs % ⚠
- [x] Defects (Prod / Non-Prod) — counts and time
- [x] Leakage & Rework — Defect Leakage % ⚠, Rework Effort %
- [ ] Composite & Forecast — Total Velocity/Person/Day, Forecast SP ⚠
- [x] Code review — total / mean per day / median per day
- [x] QA effort — QA hours/story, QA hours/point, Rework Rate, Bug fix lead time/effort
- [ ] AI vs human slicing  (needs consistent `ai-generated` label)

## 4. Seniority breakdown  (pick one)

- [x] Show A1-A2 / A3-A4 / A5+ split
- [ ] Team total only

## 5. Output format  (tick any)

- [x] Markdown (.md)
- [x] HTML (with SVG charts + Graphviz lineage)
- [x] PDF

## 6. Data source  (pick one)

- [x] Jira / Atlassian (live, via connected tool)
- [ ] `.sdlc/` working tree
- [ ] Paste data manually

## 7. Output location

- Path: `reports/snapshots/`  (dated, append-only — snapshots are never overwritten)

---

**Notes**

- ⚠ marks metrics whose formulas were reconstructed from images and await confirmation
  (Capacity on Bugs % denominator, Defect Leakage % basis, Forecast SP basis). See
  `metrics/delivery-capacity-seniority-metrics-catalog.md`.
- HARD-to-capture metrics (Time in "Testing", QA time vs estimate, AI-vs-human) only
  appear when their inputs exist; otherwise they are omitted rather than shown blank.
