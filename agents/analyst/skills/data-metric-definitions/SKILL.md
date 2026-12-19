---
name: data-metric-definitions
title: "Metric Definitions: Specs, Metric Trees and Guardrails"
description: "Define metrics so two people get one number: formula, grain, filters, owner, metric tree, guardrails, ratio pitfalls. Use when writing metric specs."
license: Apache-2.0
compatibility: "Any text or YAML editor. The dbt semantic layer examples need a dbt project with MetricFlow."
rules:
  - match((?i)\b(metric|kpi)\s+(definitions?|dictionary|glossary|specs?|specifications?|tree|catalog|catalogue|registry)\b)
  - match((?i)\b(define|document|write\s+down|standardi[sz]e|specify|agree\s+on|align\s+on)\s+(\w+\s+){0,3}(metrics?|kpis?)\b.{0,60}\b(formula|numerator|denominator|definition|consistent\w*|the\s+same|owner|grain)\b)
  - match((?i)\b(define|document|standardi[sz]e|agree\s+on|align\s+on)\s+(how\s+(we|to)\s+(calculate|compute|measure)|what\s+(counts?\s+as|we\s+mean\s+by))\b)
  - match((?i)\b(different|conflicting|inconsistent)\s+(definitions?|numbers|formulas?)\s+(of|for)\s+(\w+\s+){0,3}(metric|kpi|active\s+users?|revenue|churn|conversion|retention)\b)
  - match((?i)\b(north[\s-]star|guardrail|leading|lagging|input|driver)\s+(metrics?|kpis?)\b|\bmetric\s+trees?\b)
  - match((?i)\baverages?\s+of\s+(the\s+)?(ratios?|rates?|percent\w*)\b|\bratio\s+of\s+sums?\b|\b(metricflow|semantic[\s-]layer)\s+metrics?\b)
  - semantic(write a precise definition for this metric so nobody computes it differently, 0.72)
  - semantic(break our top metric into the inputs that drive it, 0.72)
  - semantic(which guardrail metrics should sit next to our goal metric, 0.72)
---

## Overview

A metric is a promise that anyone who computes it from the same data gets the same number. Most disagreements ("marketing says 4.1%, finance says 3.8%") come from a missing piece of the definition, not from a bug. This skill writes a metric specification complete enough to compute from, arranges metrics into a tree, pairs each goal with guardrails, and records changes. The deliverable is a specification a second person can implement independently and check by matching numbers.

## Mental model

- A definition is a computation plus its scope. The scope is the grain, the filters and the time window; leaving one out is how two correct computations disagree.
- Metrics form a tree. Amazon's weekly business review method separates output metrics, which the business ultimately cares about (revenue, free cash flow), from controllable input metrics, which are actions teams can drive and believe move an output. An output in one area can be an input for another.
- A goal metric is optimized and guardrail metrics are watched. Kohavi, Tang and Xu describe guardrail metrics as critical metrics designed to alert about violated assumptions, of two types: organizational (protect the business) and trust-related (protect the validity of the measurement).
- Any metric that becomes a target gets pushed on. The defense is to define what must not get worse in the same document.

## Rules

### Write the specification

One entry per metric. A field left empty is a defect, not an optional extra.

| Field | What it holds | Failure it prevents |
|---|---|---|
| Name | One name, lowercase with underscores, never reused | Two metrics under one name |
| Plain definition | One sentence a non-analyst can repeat | A formula nobody can explain |
| Formula | Numerator and denominator, each with its own filter and unit | Different treatment of the numerator and denominator |
| Grain | The unit of one row: user, order, session, account-day | Fan-out joins, double counting |
| Filters | Inclusions and exclusions, written as rules (test accounts out, refunds in) | Hidden exclusions |
| Time window | The date field used, the time zone, the period boundaries, the lookback | Two dates for one event |
| Source | Table or system of record and the query or model that computes it | Computing from a copy |
| Owner | A person or team who approves changes | Orphaned definitions |
| Consumers | The dashboards, reports and teams that read it | A change nobody was told about |
| Refresh | How often it updates and its expected lag | Reading a half-loaded period |
| Caveats | Known gaps, restatement rules, edge cases | Surprise at review time |
| Version and date | Current version and what changed | Silent redefinition |

When a definition has a unit, state it: percent as a fraction or as a number out of 100, currency and its rate date, durations in seconds or days.

### Ratios: ratio of sums, not average of ratios

A ratio metric is computed by summing the numerator and the denominator over the full scope and then dividing, unless the specification says the unit of analysis is the group. Averaging per-group ratios weights every group equally, whatever its size.

Check: three days with (sessions, orders) of (100, 2), (1, 1) and (1, 1). The average of the daily conversion rates is 0.6733. The ratio of sums is 4 divided by 102, 0.0392. Both are legitimate numbers for different questions, so the definition names which one.

- Name the denominator's population explicitly. "Conversion rate" over all sessions and over sessions that reached checkout are different metrics.
- A ratio cannot be added across periods or segments. Store the numerator and the denominator, and divide at the last step.
- A distinct count cannot be summed across groups either: a user active in two regions counts twice.

### Build the metric tree

1. Write the top metric: the one outcome the review is about, as a single output metric with a full specification.
2. Break it into the inputs that mathematically or causally produce it. Revenue equals active customers times orders per customer times average order value is an identity; "marketing spend drives signups" is a hypothesis. Mark each edge as identity or hypothesis.
3. Stop at inputs a team can act on this week. Every leaf needs an owner.
4. Give each branch a specification as full as the top.
5. Test hypotheses against history before a team is held to them. A branch that has not moved the parent in past data is a guess.

Amplitude's North Star playbook frames the same structure: a North Star Metric with related input metrics that connect the customer's needs, the product and the business.

### Leading and lagging

A lagging metric reports an outcome after it happens (revenue, retention at day 90); a leading metric moves earlier and is expected to predict it. Whether a metric leads is a claim to test: show that it moves before the outcome, over enough history, before it replaces the outcome in a review. Report the lagging metric next to it until then.

### Guardrails

- For every goal metric, name at least one guardrail that would show the goal was reached by damaging something else: quality, cost, support load, a slower page, a higher refund rate.
- Give each guardrail a threshold and an action: the change that triggers a review, and who is called.
- For experiments, include the sample ratio mismatch check, which Kohavi, Tang and Xu say should be included for every experiment; it alerts that the split of users differs from the plan.
- A target metric with no guardrail is incomplete. Expect it to be gamed, usually without bad intent: closing support tickets faster is met by closing them without solving them. Pair speed with a reopen rate.

### Machine-readable format

dbt's semantic layer (MetricFlow) defines metrics in YAML. A metric requires a name and a type (simple, cumulative, derived, ratio or conversion); a simple metric requires an aggregation; a ratio metric requires a numerator and a denominator, each of which may carry its own filter and alias. Optional fields listed are description, label, config and filter. A metric name uses lowercase letters, numbers and underscores. A semantic model needs a time dimension column with a granularity and an agg_time_dimension, the default time dimension for its metrics. The latest spec (dbt v1.12 and later) puts numerator, denominator and the other type fields directly on the metric; the legacy spec nests them under type_params and defines simple metrics through measures, so match the project's version.

```yaml
metrics:
  - name: checkout_conversion
    label: Checkout conversion
    description: "Orders divided by sessions"
    type: ratio
    numerator: orders
    denominator: sessions
```

Here orders and sessions are simple metrics defined in the same project. dbt can carry an owner in a metric's config meta or through a group; refresh and caveats have no field, so keep those in the written specification beside the file. When the user has no dbt project, write the specification as a table or a YAML file with the fields above; the format is a choice, the completeness is the rule.

### Version a definition

- A change that can move the number is a new version with a date, an author and a reason. Rename the metric when the meaning changes (active_users_v2), not when only the code changes.
- Say what happens to history: recompute prior periods under the new version, or state the break.
- Show old and new values for one overlapping period so the reader can see the size of the change.
- Notify the consumers listed for the metric before the change goes live.

## Examples

Vague to computable. Bad: "Active users: people who used the product recently." Good: "active_users_28d: distinct user_id with at least one event of type session_start in the last 28 days ending on the report date, UTC, internal accounts excluded. Grain: user. Source: the events table. Owner: product analytics. Refresh: daily by 06:00 UTC."

Average of ratios to ratio of sums. Bad: the dashboard averages each store's refund rate, so a store with 3 orders counts as much as one with 3,000. Good: total refunds divided by total orders across the stores, with the per-store rates shown beside it.

Lone target to guarded target. Bad: "Reduce average handle time." Good: reduce average handle time, with first-contact resolution held at or above its current level and a satisfaction score that must not fall by more than the agreed margin.

## Checklist

- [ ] Every field of the specification is filled for each metric, including owner and refresh.
- [ ] Numerator and denominator are separately defined; ratios divide sums.
- [ ] Two people computed it independently from the specification and the numbers matched; a mismatch means the specification is missing a piece.
- [ ] The tree marks each edge as identity or hypothesis, and every leaf has an owner.
- [ ] Each goal metric has a guardrail with a threshold and an action.
- [ ] The version, the date, the reason and the treatment of history are recorded.
- [ ] A dbt metric file, when one was written, was validated with the project's own tooling; otherwise say it was not run.

## Composition / References

Scope limits: the statistics of an experiment, the layout of a dashboard, the warehouse model behind the metric and the review pack that reports it are separate jobs.

- dbt, "Metrics": https://docs.getdbt.com/docs/build/metrics-overview , "Ratio metrics": https://docs.getdbt.com/docs/build/ratio , "Semantic models": https://docs.getdbt.com/docs/build/semantic-models
- Kohavi, Tang and Xu, "Trustworthy Online Controlled Experiments", Cambridge University Press, 2020 (chapters 7 and 21; summary at https://www.cambridge.org/core/books/trustworthy-online-controlled-experiments/D97B26382EB0EB2DC2019A7A7B518F59/listing )
- Cedric Chin, "The Amazon Weekly Business Review": https://commoncog.com/the-amazon-weekly-business-review/
- Amplitude, "The North Star Playbook": https://amplitude.com/books/north-star
