# QA & Delivery Effort Metrics Catalog

## Purpose

Define metrics for tracking QA effort, first-pass quality, bug-fix economics, and AI-vs-human delivery impact, sourced from Jira time-tracking and changelog data.

**Scope**: QA effort, rework, bug-fix lead time and effort, estimate accuracy, AI-attributed work

**Target Audience**: Dev Leads, QA Leads, Project Managers, Business Analysts

**Integration**: Reference this catalog when reporting iteration quality, QA capacity, and AI impact. Pairs with the Delivery and Quality catalogs.

---

## Overview

These metrics answer: **How much QA effort do we spend, how good is first-pass quality, and what is AI's measured impact?**

**Categories**:

1. **QA Effort Metrics** - QA hours per story, QA hours per story point (2 metrics)
2. **First-Pass Quality Metrics** - Rework rate (1 metric)
3. **Bug Economics Metrics** - Bug fix lead time, bug fix effort (2 metrics)
4. **AI Impact Metrics** - AI vs human sliced metrics (1 metric)
5. **Cycle & Accuracy Metrics** - Time in Testing, QA time vs estimate (2 metrics)

**Philosophy**: Measure what Jira already captures first; add behavior change only where the signal justifies the discipline.

**Data Source**: Jira (time-tracking on Testing/Bug subtasks, story points, status changelog, `ai-generated` label).

---

## Implementation Readiness

| Status | Meaning |
|--------|---------|
| DONE | Captured today; no new behavior required |
| EASY | Data present; needs a calculation, not behavior change |
| MEDIUM | Needs labelling or light behavior discipline |
| HARD | Needs a workflow or estimation practice change before data is reliable |

---

## QA Effort Metrics

### Metric 1: QA Hours per Story

**Definition**: QA effort spent per user story

**Why It Matters**: Reveals QA cost per delivered unit; feeds capacity planning

**Data Source**: Jira — Testing Task time-tracking

**Collection Method**: Sum of Time Spent logged on the Testing Task

**Formula**: `QA hours per story = Σ Time Spent on Testing Task`

**Baseline (current)**: Range 0.5–6.0 h across 7 tasks (e.g. EMA-163 = 6.0 h)

**Process Change**: Low — already logged

**Owner**: Dev Lead / QA

**Automation**: DONE — captured natively in Jira

---

### Metric 2: QA Hours per Story Point

**Definition**: QA effort normalized by story size

**Why It Matters**: Comparable QA cost across stories of different sizes; flags estimation or test-design outliers

**Data Source**: Jira (Time Spent and Story Points fields populated); calculation in Confluence or sheet

**Collection Method**: Divide logged QA time by story points

**Formula**: `QA hours per point = Time Spent ÷ Story Points`

**Baseline (current)**: ~1 QA hour/point for feature work (median 1.0, range 0.75–1.20); infra much lower (0.11–0.25)

**Process Change**: Low

**Owner**: Dev Lead / QA

**Automation**: EASY — calculation not rendered live by the Jira macro; compute in Confluence/sheet

---

## First-Pass Quality Metrics

### Metric 3: Rework Rate

**Definition**: First-pass quality — how often a story fails testing

**Why It Matters**: Direct signal of upstream quality; high rework drives hidden cost and cycle-time inflation

**Data Source**: Jira — JQL on status history (changelog-derived; no tooling or labels required)

**Collection Method**: Count testing tasks that ever entered "Failed Testing", divide by all testing tasks. Use JQL `status WAS "Failed Testing"`.

**Formula**: `Rework rate = Reworked testing tasks ÷ All testing tasks`

**Baseline (current)**: 1 of 10 = 10%

**Process Change**: Low

**Owner**: QA Lead

**Automation**: DONE — derivable from changelog via JQL

> **Not to be confused with** "Rework Effort %" in the Delivery & Capacity catalog, which is an effort ratio (defect hours ÷ story hours). This metric is a first-pass fail rate.

---

## Bug Economics Metrics

### Metric 4: Bug Fix Lead Time

**Definition**: Elapsed time from bug found to bug fixed

**Why It Matters**: Responsiveness to defects; complements MTTR for in-flight work

**Data Source**: Jira (timestamps live; elapsed via calculation or native Resolution Time report)

**Collection Method**: Subtract Bug Task created timestamp from resolved timestamp

**Formula**: `Bug fix lead time = Resolved − Created`

**Baseline (current)**: EMA-188 ≈ 3.3 h (thin data, 1 bug)

**Process Change**: Low

**Owner**: Dev Lead

**Automation**: EASY — timestamps captured (DONE); elapsed is a calculation or native report

---

### Metric 5: Bug Fix Effort

**Definition**: Hours spent fixing a found bug

**Why It Matters**: Cost of defects that escape to testing; pairs with rework rate

**Data Source**: Jira — Bug Task subtask

**Collection Method**: Native Time Spent logged on the Bug Task

**Formula**: `Bug fix effort = Σ Time Spent on Bug Task`

**Baseline (current)**: EMA-188 = 5 min

**Process Change**: Low

**Owner**: Dev Lead

**Automation**: DONE — captured natively in Jira

---

## AI Impact Metrics

### Metric 6: AI vs Human (Sliced Metrics)

**Definition**: The AI impact itself — every other metric split by AI vs human attribution

**Why It Matters**: Quantifies AI's measured effect on QA effort, rework, and bug economics rather than asserting it

**Data Source**: Jira — `ai-generated` label on testing and bug subtasks, applied consistently

**Collection Method**: Filter or group any metric in this catalog by the `ai-generated` label

**Formula**: For any metric M: `M(AI)` and `M(human)` = M computed over labelled vs unlabelled subset

**Baseline (current)**: Not yet sliced — partial

**Process Change**: Medium — requires labelling discipline

**Owner**: PM / BA

**Automation**: HARD — needs consistent labelling in place first

---

## Cycle & Accuracy Metrics

### Metric 7: Time in "Testing" (Cycle Time)

**Definition**: Duration a ticket spends in the "Testing" status

**Why It Matters**: Test-phase cycle time; surfaces QA bottlenecks distinct from QA effort

**Data Source**: Jira changelog / cycle-time report

**Collection Method**: Measure elapsed time the ticket holds "Testing" status

**Formula**: `Time in Testing = Σ duration in "Testing" status`

**Baseline (current)**: Not reliable today

**Process Change**: Medium–High — move ticket to "Testing" at test start, not at close

**Owner**: QA Lead

**Automation**: HARD — requires workflow behavior change before data is trustworthy

---

### Metric 8: QA Time vs Estimate

**Definition**: QA estimate accuracy

**Why It Matters**: Validates estimation practice; feeds capacity forecasting

**Data Source**: Jira — requires QA time estimates added (only story points captured today)

**Collection Method**: Divide actual QA time by estimated QA time

**Formula**: `QA estimate accuracy = Actual QA time ÷ Estimated QA time`

**Baseline (current)**: No data — not captured

**Process Change**: High — new estimation practice required

**Owner**: PM / BA

**Automation**: HARD — no estimates logged yet

---

## Adoption Sequence

Sequence by readiness, lowest friction first:

1. **Now (DONE)**: QA hours per story, Rework rate, Bug fix effort
2. **Next (EASY calc)**: QA hours per story point, Bug fix lead time
3. **Then (labelling)**: AI vs human slicing — establish `ai-generated` label discipline
4. **Later (behavior/estimation change)**: Time in Testing, QA time vs estimate

---

## Source

Requested metrics captured in session `Metrics-Requested`. See
`sessions/Metrics-Requested/request.md` for the original specification and
mapping decisions.
