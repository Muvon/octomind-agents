---
name: developer-approach-selection
title: "Choose a Software Engineering Approach"
description: "Compare implementation and architecture options using codebase evidence, constraints, tradeoffs and targeted tests before planning or coding."
license: Apache-2.0
compatibility: "Requires read access to the relevant code and project constraints; measurements may need local test or benchmark commands."
rules:
  - match((?im)^\s*(?:decision:\s*)?which\s+approach\s+should\s+(?:we|i)\s+take\s*(?:[?!.]\s*)?$)
  - match((?i)\b(?:which|what|choose|pick|select|decide)\b[^.!?\n]{0,32}\b(?:implementation|engineering|architecture|technical)\s+(?:approach|option|tradeoffs?|design)\b)
  - match((?i)\b(?:should\s+(?:we|i)\s+|decision:\s*)?(?:patch|extend|reuse|replace|rewrite)\s+(?:the|this|our)\s+(?:parser|adapter|module|service|component|library|implementation)\b[^.!?\n]{0,30}\bor\s+(?:patch|extend|reuse|replace|rewrite|use|build)\b)
  - match((?i)\b(?:sqlite|postgres(?:ql)?|mysql|redis|duckdb)\s+(?:or|vs\.?|versus)\s+(?:sqlite|postgres(?:ql)?|mysql|redis|duckdb)\b)
  - semantic(choose between keeping our existing implementation and introducing a new dependency, 0.76)
  - semantic(recommend the technical design option based on project constraints and tradeoffs, 0.76)
---

## Overview

Use this to choose an engineering approach before making an execution plan. A recommendation is enough unless the user asks for implementation. Keep a significant decision's context and consequences in the project's decision record if requested.

## Mental model

The best option is the least costly to own that satisfies the actual contract and risks. Simplicity is a default, not evidence that a smaller change works.

## Rules

1. Read the owning abstraction, callers and prior decisions. State the outcome, hard constraints (compatibility, correctness, performance or operations) and one check that proves the option works. Ship needs and preferences are different.
2. Compare the current approach or smallest change with the strongest viable alternative. Eliminate options that violate hard constraints. Look at failure modes, migration and rollback, and ongoing operational cost before comparing effort. Tie each consequential claim to local code, measured behavior or the installed/upstream version's contract; label assumptions.
3. If a plausible unknown could reverse the choice, name the question and run the smallest reversible proof (a representative benchmark, compatibility test or spike) when possible. Use code for cost or capacity sensitivity rather than invented scores. If evidence remains missing, recommend conditionally; don't invent the decisive result or start a rewrite to assess it.
4. Give the choice, the decisive tradeoff, the strongest rejected option and any proof required before rollout, even if the choice is clear. For shared state, require evidence that representative concurrency meets correctness and performance targets and that recovery after interruption preserves state and meets recovery targets. Name what would reverse the choice: a rejected option is viable only when every disqualifying constraint is satisfied or no longer applies. In a decision record, also capture context and consequences.

## Examples

- A single local writer and an existing SQLite dependency favor SQLite if latency and recovery pass; sustained simultaneous writes that cannot queue or separate hosts needing direct concurrent writes favor evaluating a client/server database. Verify topology and write workload instead of picking by database popularity.

## Checklist

- [ ] The proposed approach satisfies the real contract; any unverified requirement is explicit.
- [ ] Evidence, the smallest next check and what flips the choice are clear.

## References

- [Michael Nygard, Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions): record context, decision and consequences for significant changes.
- [SQLite project, Appropriate Uses for SQLite](https://sqlite.org/whentouse.html): local storage and concurrent-writer tradeoffs.
