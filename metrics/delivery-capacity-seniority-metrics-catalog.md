# Delivery & Capacity Metrics Catalog (Seniority-Based)

## Purpose

Define time-tracking-based delivery, capacity, and defect metrics with per-seniority slicing and FTE normalization, for sprint-level forecasting and workload analysis.

**Scope**: Story-point delivery, hours velocity, capacity/FTE, prod vs non-prod defects, leakage, rework, composite velocity, forecast, code review

**Target Audience**: Project Managers, Delivery Leads, Dev Leads, Business Analysts

**Integration**: Pairs with the Delivery and Quality catalogs. This catalog is the time-tracking / seniority operationalization; the Delivery catalog holds the team-level DORA and flow view.

---

## Overview

These metrics answer: **How much did we deliver, by whom (seniority), at what cost in hours, and what does that forecast?**

**Categories**:

1. **Story-Point Delivery** (3 metrics + seniority parts)
2. **Hours Velocity** (5 metrics + seniority parts)
3. **Capacity & FTE** (6 metrics)
4. **Defects — Prod / Non-Prod** (6 part-of-metric building blocks)
5. **Leakage & Rework** (4 metrics)
6. **Composite & Forecast** (3 metrics)
7. **Code Review** (3 metrics)

**Defining model** (absent from the other catalogs):

- **Seniority slicing**: every delivery metric splits into A1-A2 / A3-A4 / A5+.
- **FTE normalization**: capacity derived from logged hours (÷ 8 working hours, ÷ sprint working days).
- **Prod vs Non-Prod defect separation** throughout.
- **Velocity in hours** alongside story points.

**Period (all metrics)**: Sprint duration, typically 14 calendar days = **10 working days**. The divisor `10` below is the working-day count. Adjust the divisor if your sprint length differs.

**Data Source**: Time-tracking system (Jira or equivalent), resource plan.

> **Formula note**: Formulas below are reconstructed from the source descriptions and worked examples; the originals were supplied as images. See `Reconstruction Notes` at the end. Two formulas (marked ⚠) are ambiguous in the source and use the most standard interpretation.

---

## 1. Story-Point Delivery

### Metric 1: Total Story Points Delivered

**Type**: Metric

**Definition**: Cumulative story points the team closed (delivered) in the iteration. Basis for delivery forecasting; use the trailing 3–5 sprints.

**Data Source**: Time-tracking system (closed SP in iteration)

**Formula**: `Total SP Delivered = Σ (closed story points in iteration)`

**Owner**: Project Manager / Dev Lead

#### Part of Metric: Total Story Points Delivered (A1-A2 / A3-A4 / A5+)

**Type**: Part of Metric

**Definition**: Total SP delivered split by employee seniority band.

**Collection**:
1. Extract total closed SP for the iteration from the time-tracking system.
2. Attribute each closed item's SP to the owner's seniority band; sum per band.

**Formula**: `SP Delivered (band) = Σ (closed SP for members in {A1-A2 | A3-A4 | A5+})`

**Example** (per band, weekly):

| Seniority | User | Week 1 | Week 2 | SP |
|---|---|---|---|---|
| A2 | User 1 | 1.00 | 0.00 | 1.00 |
| A3 | User 2 | 0.00 | 2.00 | 2.00 |
| A3 | User 3 | 2.00 | 3.00 | 5.00 |
| A4 | User 4 | 3.00 | 1.00 | 4.00 |

---

### Metric 2: Average Story Points Delivered Per Person

**Type**: Metric

**Definition**: Average SP contribution per contributing person (closed SP > 0) in the iteration. Indicator of team productivity.

**Collection**:
1. Count persons participating in the sprint.
2. Count contributing persons (closed SP > 0).

**Formula**: `Avg SP / Person = Total SP Delivered ÷ Persons (closed SP > 0)`

**Owner**: Project Manager

#### Part of Metric: Average SP Per Person (A1-A2 / A3-A4 / A5+)

**Formula**: `Avg SP / Person (band) = SP Delivered (band) ÷ Persons in band (closed SP > 0)`

---

### Metric 3: Average Daily Story Points Delivered Per Person

**Type**: Metric

**Definition**: Per-person SP delivery normalized to a working day.

**Formula**: `Avg Daily SP / Person = (Avg SP / Person) ÷ 10`

**Note**: `10` = sprint working days. Adjust if sprint length differs.

#### Part of Metric: Average Daily SP Per Person (A1-A2 / A3-A4 / A5+)

**Formula**: `Avg Daily SP / Person (band) = (Avg SP / Person (band)) ÷ 10`

---

## 2. Hours Velocity

### Part of Metric: Total Time Spent on Stories (Velocity)

**Type**: Part of Metric

**Definition**: Cumulative hours the team logged on user stories in the iteration. "Velocity" here is measured in hours, not points.

**Data Source**: Time-tracking system (hours on closed stories)

**Formula**: `Velocity (hours) = Σ (hours logged on closed stories)`

#### Total Time Spent on Stories (Velocity) (A1-A2 / A3-A4 / A5+)

**Formula**: `Velocity (band) = Σ (story hours for members in band)`

**Example** (per band, weekly):

| Seniority | User | Week 1 | Week 2 | Hours |
|---|---|---|---|---|
| A2 | User 1 | 17.00 | 41.58 | 58.58 |
| A3 | User 2 | 0.00 | 0.00 | 0.00 |
| A3 | User 3 | 0.00 | 3.00 | 3.00 |
| A4 | User 4 | 126.75 | 39.50 | 166.25 |

---

### Metric 4: Velocity / Person

**Type**: Metric

**Definition**: Average hours each contributing team member (time > 0) spent on stories per sprint. Shows workload distribution.

**Formula**: `Velocity / Person = Velocity (hours) ÷ Persons (story time > 0)`

#### Part of Metric: Velocity / Person (A1-A2 / A3-A4 / A5+)

**Formula**: `Velocity / Person (band) = Velocity (band) ÷ Persons in band (story time > 0)`

---

### Metric 5: Average Time on Stories Per Person Per Day (Velocity / Person / Day)

**Type**: Metric

**Definition**: Per-person story hours normalized to a working day.

**Formula**: `Velocity / Person / Day = (Velocity / Person) ÷ 10`

#### Part of Metric: Velocity / Person / Day (A1-A2 / A3-A4 / A5+)

**Formula**: `Velocity / Person / Day (band) = (Velocity / Person (band)) ÷ 10`

---

### Metric 6: Average Time Spent on Stories Per Day Per Person (Based on Actual Capacity)

**Type**: Metric

**Definition**: Story hours per FTE per working day, using actual logged capacity rather than headcount.

**Inputs**: Velocity (hours) [Metric §2]; Total Capacity (Person) [Metric 11]

**Formula**: `= (Velocity (hours) ÷ Total Capacity (Person)) ÷ 10`

---

### Metric 7: Average Hours / SP

**Type**: Metric

**Definition**: Average hours invested per delivered story point. Efficiency of SP completion relative to time.

**Inputs**: Velocity (hours) [§2]; Total SP Delivered [Metric 1]

**Formula**: `Avg Hours / SP = Velocity (hours) ÷ Total SP Delivered`

> Distinct from `qa-delivery-effort` Metric 2 "QA Hours per Story Point" — that is QA-only hours; this is total story hours.

#### Part of Metric: Average Hours / SP (A1-A2 / A3-A4 / A5+)

**Formula**: `Avg Hours / SP (band) = Velocity (band) ÷ SP Delivered (band)`

---

## 3. Capacity & FTE

### Part of Metric: Total # Devs Working on Stories

**Definition**: Developers assigned to stories in the iteration, per the resource plan.

**Data Source**: Resource plan (count)

---

### Part of Metric: Total # Devs Working on Bugs

**Definition**: Developers assigned to bug-fixing in the iteration, per the resource plan.

**Data Source**: Resource plan (count)

---

### Part of Metric: Total Weekly Capacity (Hours)

**Definition**: Total hours logged by team members across all activities in the period.

**Formula**: `Total Capacity (Hours) = Σ (all hours reported in time-tracking)`

---

### Metric 8: Total Capacity (Person) — FTE

**Type**: Metric

**Definition**: Total full-time equivalents derived from logged hours.

**Inputs**: Total Weekly Capacity (Hours)

**Formula**: `Total Capacity (Person) = Total Capacity (Hours) ÷ (8 × 10)`

**Note**: `8` = working hours/day, `10` = sprint working days. Denominator = 80 hours per FTE-sprint. Adjust if sprint length differs.

---

### Metric 9: Total Dev Capacity Working on Stories in %

**Type**: Metric

**Definition**: Share of total available hours spent on stories.

**Inputs**: Velocity (hours) [§2]; Total Weekly Capacity (Hours)

**Formula**: `= Velocity (hours) ÷ Total Capacity (Hours) × 100`

---

### Metric 10: Total Dev Capacity Working on Bugs in % ⚠

**Type**: Metric

**Definition**: Share of total development capacity spent fixing defects in non-production.

**Inputs**: Total Time Spent on Closed Defects (Non-Prod) [§4]; Total Weekly Capacity (Hours)

**Formula (reconstructed, parallel to Metric 9)**: `= Time on Closed Defects (Non-Prod) ÷ Total Capacity (Hours) × 100`

> ⚠ Source ambiguity: the source listed "Total Time spent on All Stories (Non-Prod)" as the second input, which does not parallel Metric 9. The reconstruction above divides by Total Capacity (Hours) for consistency with "Working on Stories in %". Confirm intended denominator.

---

## 4. Defects — Prod / Non-Prod (Building Blocks)

These are part-of-metric inputs consumed by Leakage, Rework, and Composite metrics.

### Part of Metric: Total Defects Closed (Non-Prod)

**Definition**: Count of defects identified, fixed, and closed in non-production this iteration.

### Part of Metric: Total Defects Closed (Prod)

**Definition**: Count of defects closed in production this iteration.

### Part of Metric: Total Time Spent on Closed Defects (Non-Prod)

**Definition**: Cumulative hours resolving and closing non-production defects.

### Part of Metric: Total Time Spent on Closed Defects (Prod)

**Definition**: Cumulative hours resolving and closing production defects.

### Part of Metric: Total Time Spent on All Defects (Non-Prod)

**Definition**: Cumulative hours on all non-production defects (closed and open).

### Part of Metric: Total Time Spent on All Stories (Non-Prod)

**Definition**: Cumulative hours on all non-production stories (features, enhancements, tasks).

---

## 5. Leakage & Rework

### Metric 11: Defect Leakage % (Based on Spent Hours) ⚠

**Type**: Metric

**Definition**: Share of defect-resolution hours attributable to production defects. High = defects escaping non-prod; low = effective pre-prod QA.

**Inputs**: Time on Closed Defects (Prod); Time on Closed Defects (Non-Prod) [§4]

**Formula (reconstructed)**: `= Time on Closed Defects (Prod) ÷ (Time Prod + Time Non-Prod) × 100`

> ⚠ Source states "ratio of time spent on closed defects in Prod and non-prod." Standard leakage = escaped ÷ total, used above. Alternative reading is Prod ÷ Non-Prod. Confirm.

> Related: Quality catalog Metric 6 "Defect Escape Rate" — same concept, generic definition. This is the time-tracking operationalization.

---

### Metric 12: Defect Leakage % (Based on Defect Count)

**Type**: Metric

**Definition**: Count-based counterpart to Metric 11. Analyze the two together.

**Inputs**: Defects Closed (Prod); Defects Closed (Non-Prod) [§4]

**Formula (reconstructed)**: `= Defects Closed (Prod) ÷ (Defects Prod + Defects Non-Prod) × 100`

---

### Metric 13: Rework Effort % (For Closed Tasks)

**Type**: Metric

**Definition**: Ratio of time on closed non-prod defects to story time (velocity). High = more time fixing than delivering.

**Inputs**: Time on Closed Defects (Non-Prod) [§4]; Velocity (hours) [§2]

**Formula**: `= Time on Closed Defects (Non-Prod) ÷ Velocity (hours) × 100`

> **Not to be confused with** `qa-delivery-effort` Metric 3 "Rework Rate", which is a first-pass fail rate (failed-testing tasks ÷ all testing tasks). This metric is an effort ratio.

---

### Metric 14: Rework Effort % (For All Tasks)

**Type**: Metric

**Definition**: Ratio of all non-prod defect time to all non-prod story time.

**Inputs**: Time on All Defects (Non-Prod); Time on All Stories (Non-Prod) [§4]

**Formula**: `= Time on All Defects (Non-Prod) ÷ Time on All Stories (Non-Prod) × 100`

---

### Metric 15: Average Time Spent on Each Defect (Non-Prod)

**Type**: Metric

**Formula**: `= Time on Closed Defects (Non-Prod) ÷ Defects Closed (Non-Prod)`

---

### Metric 16: Average Time Spent on Each Defect (Prod)

**Type**: Metric

**Formula**: `= Time on Closed Defects (Prod) ÷ Defects Closed (Prod)`

> Related: `qa-delivery-effort` Metric 5 "Bug Fix Effort" (per-bug effort, no prod/non-prod split).

---

## 6. Composite & Forecast

### Part of Metric: Total Time Spent (Stories + Non-Prod Defects + Prod Defects)

**Formula**: `= Velocity (hours) + Time on Closed Defects (Non-Prod) + Time on Closed Defects (Prod)`

---

### Metric 17: Total Velocity (Stories + Defects) Per Person Per Day

**Type**: Metric

**Definition**: Productive time per FTE per day across stories and defects. High = strong utilization (watch for overload); low = underutilization or unmeasured work.

**Inputs**: Total Time Spent (Stories + Defects); Total Capacity (Person) [Metric 8]

**Formula**: `= (Total Time Spent (Stories + Defects) ÷ Total Capacity (Person)) ÷ 10`

---

### Metric 18: Forecast in SPs Based on Actual Time Spent and Capacity ⚠

**Type**: Metric

**Definition**: Projected deliverable story points given past delivery and current story-capacity utilization.

**Inputs**: Total SP Delivered [Metric 1]; Total Dev Capacity Working on Stories in % [Metric 9]

**Formula (reconstructed)**: `Forecast SP = Total SP Delivered ÷ (Capacity on Stories % ÷ 100)`

> ⚠ Reconstruction: normalizes delivered SP to full story-capacity. The source formula was an image. Confirm the intended capacity basis (e.g., trailing-average vs current-sprint).

---

## 7. Code Review

### Metric 19: Time Spent on Code Review

**Type**: Metric

**Definition**: Total cumulative hours on code review in the period.

**Formula**: `= Σ (hours logged to code review)`

> Distinct from Delivery catalog Metric 9 "Code Review Queue Depth" (a count of pending reviews, not time).

---

### Metric 20: Average Time Spent on Code Review Per Day

**Type**: Metric

**Collection**:
1. Extract code-review time from the time-tracking system.
2. Divide by sprint length (e.g., 5 or 10 days).
3. Take the mean across daily values.

**Formula**: `= mean( daily code-review hours )`

**Note**: Compare mean and median; aim for the median.

---

### Metric 21: Average Time Spent on Code Review (Median) Per Day

**Type**: Metric

**Formula**: `= median( daily code-review hours )`

**Note**: Prefer this over the mean; it resists outlier days.

---

## Adoption Sequence

1. **Building blocks first**: capture story SP/hours, defect counts/hours (prod vs non-prod), code-review hours, total logged hours.
2. **Capacity**: derive Total Weekly Capacity → Total Capacity (Person).
3. **Per-seniority + per-person**: requires seniority mapping on each contributor.
4. **Ratios**: leakage, rework effort, capacity-allocation %.
5. **Forecast**: only once trailing 3–5 sprints of clean data exist.

---

## Reconstruction Notes

- All formulas reconstructed from source descriptions and worked examples; originals were images.
- Divisor `10` = sprint working days (14 calendar days). The source wording conflates "14 days" with the ÷10 divisor; ÷10 (working days) is preserved.
- FTE denominator = 8 working hours × 10 days = 80 hours.
- Three formulas flagged ⚠ are ambiguous in the source and use the most standard interpretation: Metric 10 (bug capacity % denominator), Metric 11 (leakage as escaped ÷ total), Metric 18 (forecast capacity basis). Confirm before operational use.

## Source

Requested metrics captured in session `Delivery-Capacity-Metrics`. See
`sessions/Delivery-Capacity-Metrics/request.md` for the original specification.
