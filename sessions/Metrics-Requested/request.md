# Session: Metrics-Requested

**Date**: 2026-06-23
**Requested by**: William
**Scope**: Add 8 QA / delivery-effort metrics to the sdlc-reports bundle and reflect them across the proper files.

---

## Deliverables produced this session

| Artifact | Path | Change |
|----------|------|--------|
| QA & Delivery Effort Metrics Catalog | `metrics/qa-delivery-effort-metrics-catalog.md` | New — the 8 metrics, framework format |
| Metrics index | `metrics/README.md` | Updated — added catalog #6 |
| Skill | `skills/sdlc-reports/SKILL.md` | Updated — QA effort metric source + iteration-report QA section |
| Bundle README | `README.md` | Updated — contents tree includes new catalog |
| Session record | `sessions/Metrics-Requested/request.md` | This file |

---

## Original request (as specified)

8 metrics, Jira-sourced, with calculation, implementation, process change, baseline, owner, and automation status.

| Metric | Measures | Calculation | Implementation / Tools | Process Change | Baseline | Owner | Automate? |
|--------|----------|-------------|------------------------|----------------|----------|-------|-----------|
| QA hours per story | QA effort per user story | Σ Time Spent on Testing Task | Jira — Testing Task time-tracking | Low (already logged) | 0.5–6.0 h across 7 tasks (EMA-163 = 6.0 h) | Dev Lead / QA | DONE |
| QA hours per story point | Effort normalised by size | Time Spent ÷ Story Points | Jira fields; calc in Confluence/sheet | Low | ~1 h/pt feature (median 1.0, 0.75–1.20); infra 0.11–0.25 | Dev Lead / QA | EASY (calc not live in Jira macro) |
| Rework rate | First-pass quality | Reworked testing tasks ÷ all testing tasks | Jira JQL `status WAS "Failed Testing"` (changelog) | Low | 1 of 10 = 10% | QA Lead | DONE |
| Bug fix lead time | Found → fixed | Bug resolved − created | Jira timestamps; native Resolution Time report | Low | EMA-188 ≈ 3.3 h (1 bug) | Dev Lead | EASY (elapsed is a calc) |
| Bug fix effort | Hours fixing a bug | Native Time Spent on Bug Task | Jira — Bug Task subtask | Low | EMA-188 = 5 min | Dev Lead | DONE |
| AI vs human (sliced) | AI impact itself | Group any metric by `ai-generated` label | Jira — `ai-generated` label on subtasks | Medium (discipline) | Not yet sliced — partial | PM / BA | HARD (needs labelling first) |
| Time in "Testing" (cycle time) | Test-phase duration | Time in "Testing" status | Jira changelog / cycle-time report | Medium–High (move to "Testing" at test start) | Not reliable today | QA Lead | HARD (workflow change) |
| QA time vs estimate | Estimate accuracy | Actual QA time ÷ estimated QA time | Jira — add time estimates (only points today) | High (new estimation practice) | No data — not captured | PM / BA | HARD (no estimates yet) |

---

## Mapping decisions

- Grouped the 8 into 5 categories: QA Effort, First-Pass Quality, Bug Economics, AI Impact, Cycle & Accuracy.
- Preserved all baselines, owners, ticket examples (EMA-163, EMA-188), and automation status verbatim.
- Added an `Implementation Readiness` legend (DONE / EASY / MEDIUM / HARD) to carry the automate-status column into the catalog.
- Added an `Adoption Sequence` ordering the metrics by friction, lowest first.
- AI vs human is defined as a cross-cutting slice over the other metrics, not a standalone number, matching the request intent.
