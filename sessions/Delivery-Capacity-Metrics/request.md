# Session: Delivery-Capacity-Metrics

**Date**: 2026-06-23
**Requested by**: William
**Scope**: Add a SoftServe-style delivery, capacity, and defect metrics framework (seniority-based, time-tracking-sourced) to the bundle after confirming it was not already covered by the existing catalogs.

---

## Coverage check (why this is a new catalog)

The requested set is not in the existing catalogs. Defining features absent everywhere else:

- Seniority slicing (A1-A2 / A3-A4 / A5+)
- FTE/capacity normalization from logged hours (÷8 hrs, ÷10 days)
- Prod vs non-prod defect separation
- Velocity expressed in hours, alongside story points

Closest existing cousins (kept, not merged): Delivery M5 Story Point Velocity, Delivery M9 Code Review Queue Depth, Quality M6 Defect Escape Rate, `qa-delivery-effort` M3 Rework Rate and M5 Bug Fix Effort.

---

## Deliverables produced this session

| Artifact | Path | Change |
|----------|------|--------|
| Delivery & Capacity catalog | `metrics/delivery-capacity-seniority-metrics-catalog.md` | New — 21 metrics + building blocks |
| Metrics index | `metrics/README.md` | Updated — added catalog #7 |
| QA effort catalog | `metrics/qa-delivery-effort-metrics-catalog.md` | Updated — Rework disambiguation note |
| Skill | `skills/sdlc-reports/SKILL.md` | Updated — delivery_capacity metric source |
| Session record | `sessions/Delivery-Capacity-Metrics/request.md` | This file |

---

## Collision decisions

- **Rework**: kept both. `qa-delivery-effort` "Rework Rate" = first-pass fail rate. New "Rework Effort %" = defect-hours ÷ story-hours. Cross-referenced both ways.
- **Leakage vs Escape Rate**: kept both. New "Defect Leakage %" (hours and count, prod/non-prod) is the time-tracking operationalization; Quality M6 "Defect Escape Rate" stays as the generic concept. Upstream Quality catalog left pristine.

---

## Formula reconstruction

Source formulas were images and did not transfer. All formulas reconstructed from the textual logic and worked examples, each marked "reconstructed" in the catalog.

**Conventions applied**:
- Divisor `10` = sprint working days (14 calendar days). Source wording conflates the two; ÷10 preserved.
- FTE denominator = 8 working hours × 10 days = 80 hours.

**Flagged ambiguous (⚠) — confirm before operational use**:
1. Metric 10 (Dev Capacity on Bugs %): denominator reconstructed as Total Capacity (Hours) for parallelism with the Stories % metric; source listed a non-parallel input.
2. Metric 11 (Defect Leakage % by hours): reconstructed as Prod ÷ (Prod + Non-Prod); alternative reading is Prod ÷ Non-Prod.
3. Metric 18 (Forecast in SPs): reconstructed as SP Delivered ÷ (Capacity-on-Stories % ÷ 100); capacity basis (trailing-avg vs current) unconfirmed.

---

## Open items for William

- Provide the original formula images (or confirm reconstructions) for Metrics 10, 11, 18.
- Confirm seniority band mapping source (which field carries A-level on each contributor).
