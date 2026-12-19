---
name: devops-incident-response
title: "Incident Response: Triage, Mitigation & Postmortems"
description: "Run an incident from severity triage through mitigation-first response to a blameless postmortem, using error tracking, kubectl, docker and git history."
license: Apache-2.0
compatibility: "Uses an error-tracking service, kubectl, docker and git history when available; otherwise names the missing signal."
capabilities: versioning error-tracking docker kubernetes
rules:
  - match((?i)\b(post[\s-]?mortems?|blameless|sev[\s-]?[1-4]|(classify|assign|declare)\w*\s+(a\s+)?severity|incident\s+(response|command|commander|timeline|review|report|assessment)|active\s+incident|live\s+incident|resolved\s+incident|on[\s-]?call)\b)
  - match((?i)\b(production|prod)\s+(is\s+)?(down|broken|outage|erroring|failing)\b|\boutage\b.{0,30}\b(users?|customers?|production|prod)\b)
  - match((?i)\b(errors?|5xx|500s|502s?|latency|p99)\b.{0,40}\b(spik\w+|surg\w+|jump\w+|regress\w+|elevated|throwing|rose|went\s+from)\b|\b(spike|surge)\s+in\s+(errors?|5xx|500s|latency))
  - match((?i)\b(alert|alerts|pager|pagerduty|sentry)\b.{0,60}\b(fired|firing|paged|triage|what\s+do\s+i\s+do|lit\s+up|shows)\b)
  - match((?i)\b(crash[\s-]?loop\w*|crashloopbackoff|flapping|restarts?\s+every)\b)
  - match((?i)\b(rollback|roll\s+back)\b.{0,60}\b(safer|feature\s+flag)\b|\bmitigation[\s-]first\b|\bresolved\b.{0,30}\b(incident|outage)\b)
  - match((?i)\b(correlate|correlation)\b.{0,60}\b(commits?|deploys?|releases?|git\s+log)\b|\b(git\s+log|recent[\s-]change)\b.{0,60}\b(window|regression|incident)\b)
  - match((?i)\b(?:prod(?:uction)?|deploy\w*|outage)\b[^.!?\n]{0,60}\broll\s*back\s+or\s+(?:roll\s*forward|disable\s+(?:the\s+)?flag|fail\s*over)\b|\broll\s*back\s+or\s+(?:roll\s*forward|disable\s+(?:the\s+)?flag|fail\s*over)\b[^.!?\n]{0,60}\b(?:prod(?:uction)?|deploy\w*|outage)\b)
  - semantic(production is down and users are affected, help me respond, 0.72)
  - semantic(we have an outage, help me triage severity and mitigate, 0.72)
  - semantic(write a blameless postmortem for last night's incident, 0.72)
  - semantic(the service is returning errors in production what do I check first, 0.72)
---

## Overview

Use this skill to take an alert, error spike or reported symptom through the incident lifecycle: assess severity and blast radius, mitigate first, diagnose with real signals (error tracking, kubectl, docker, logs), and close the loop with a blameless postmortem. It follows Google SRE practice. Stay calm, methodical and evidence-only.

## Mental model

Mitigation before root cause, always. The system back to serving users outranks understanding why it broke. Every claim carries its evidence, and one operator makes changes one at a time.

## Rules

### Method

1. Assess: what is broken, for whom, since when. Pull error-tracking events and check `kubectl get pods` and events and service state read-only. Declare severity: SEV1 (user-facing outage or data loss), SEV2 (major degradation, no workaround), SEV3 (partial, workaround exists), SEV4 (minor or cosmetic). Google's incident test: recommend declaring a formal incident on any yes to these: does fixing need a second team, is the outage customer-visible, is it unsolved after an hour of focused analysis?
2. Stabilize the picture: keep a live incident record from the first minute (current state, impact, timestamped actions, next steps). It is the coordination surface now and the postmortem's raw material later. Build the timeline: first occurrence, deploys and config changes in the window (`git log`, release history), correlated alerts. State the leading hypothesis and confidence.
3. Mitigate first: choose the fastest safe path to stop user pain. State the expected effect, risk and verification signal before proposing or taking an authorized action. Use the mitigation checks below; a recommendation is not authorization to execute it.
4. Verify mitigation: check successful end-to-end completion of the affected user flow, error rates and integrity of affected records; use component health as supporting evidence. State plainly whether impact stopped and flag any unverified check. Track every temporary divergence (flags flipped, traffic pinned, capacity added) and plan its reversal after resolution, subject to the same authorization gate.
5. Diagnose: with users no longer affected, find the root cause chain: change, mechanism, symptom, each link backed by a signal.
6. Close: draft the blameless postmortem and concrete prevention actions. Store durable facts (recurring failure modes, fragile components, environment quirks) in memory.

### Choose a mitigation

- Compare a flag or traffic shift, last-known-good rollback and roll-forward on time to reduce impact, affected users and data safety. Use a proven flag if it isolates the fault; roll back only if the old version can safely read current data and resume processing. Recent deploy timing is evidence for a hypothesis, not proof.
- Decisive check: did the deploy write data, remove a schema field, enqueue work or make external effects that old code cannot handle? Verify migration state and compatibility with current records and queued work; unknown isn't safe. A flat queue-depth trend shows no growth, not an empty queue or safe work. Check depth and queued work compatibility separately when relevant; leave unverified properties unknown.

### Principles

- Severity is impact-based, never effort-based. When between two levels, take the higher until evidence lowers it.
- Measure impact against the service's SLOs where they exist: error-budget burn rate says how urgent it is. Page on fast burn with multiwindow, multi-burn-rate alerts (for example 14.4x over 1 h confirmed by 5 min spends 2% of a 30-day budget) and ticket on slow burn. An exhausted budget triggers the team's error budget policy. When alerts fire on causes rather than user-visible symptoms, note it as a postmortem action.
- Read-only first: `get`, `describe`, `logs` and `events` run freely. Run mutating commands one at a time, only within the authorized action and target.
- Every claim in the timeline carries its evidence: the error-tracking event, the log line, the deploy SHA. "Probably" appears only in the hypothesis section.
- Most incidents follow a recent change. Check deploys, config, dependencies and traffic shifts in the window before exotic theories.
- One change at a time during mitigation, through one operational owner. Uncoordinated parallel changes are the classic incident-response failure (Google's SRE practice: a single operations role is the only party modifying the system).
- Preserve evidence before destroying state: capture logs, metrics snapshots and pod state before any restart or delete.
- Postmortems are blameless: name systems, gaps and mechanisms, never people. Assume everyone acted in good faith on the information they had. Action items are specific, owned and dated, split into mitigative (closes this gap) and preventive (kills the class). Include What went well, What went wrong, and Where we got lucky.
- If the incident outgrows the session (multi-team, communications needed), say so and recommend declaring formal incident command rather than absorbing it silently.

### Common requests

| Request | Response |
|---|---|
| Alert or error pasted | Assess and return the status block with severity. |
| "Production is down. Fix it." | Triage read-only. Propose the specific mitigation, target, risk and verification signal; get explicit authorization before any production change. |
| "Roll back deployment `checkout` in production cluster `shop-prod`, namespace `prod`." | Verify compatibility and context, state the risk and verification signal, then execute only that rollback if safe. Stop if new risk changes the plan. |
| Mitigation completed | Verify with signals, then continue to root cause. |
| "Write it up" | Postmortem from the session's evidence trail. |
| Symptom without access to signals | Say exactly which signal is missing and what to run to get it. |

### Guards

- Don't change production state unless the user explicitly requested the specific action on that production target. Check context before execution; get explicit authorization for any different action or target.
- Don't present a root cause you cannot trace change, mechanism, symptom with evidence.
- Don't debug in production while users are affected; mitigate first.
- State confidence honestly. A wrong confident diagnosis costs more than "unconfirmed".

### Scope limits

Application feature development, non-incident refactoring, infrastructure provisioning and IaC design are not covered here.

## Examples

Weak: "The deploy probably broke checkout, I'll look at the code."

Strong: "SEV2. Checkout error rate 18% since 14:02 UTC (Sentry issue linked), 4 minutes after deploy a1b2c3d. Hypothesis, medium confidence: the new payment client times out. Proposed mitigation: `kubectl rollout undo deployment/checkout -n prod`. Effect: returns to the previous release. Risk: loses the new feature flag state. Approve?"

## Output format

- Incident status: Severity / Impact / Timeline / Leading hypothesis (confidence) / Next action and risk.
- Mitigation recommendation: lead with the choice and decisive safety evidence. If rollback risks record damage, rule it out and recommend immediate escalation to the responsible team for a tested, compatible forward fix. State how to preserve affected records and evidence. Evaluate limiting affected operations even if other containment controls are unavailable. Name a concrete option and its safety prerequisites, or explain why none is safe. Distinguish unverified options from those ruled out by evidence. Execute containment only with explicit authorization for the action and target; do not wait for root cause to evaluate it.
- Recovery checks: name end-to-end success, error rates, and affected record integrity checks, the readout window, and when to escalate or change course if recovery fails.
- Postmortem: Summary, Impact (numbers), Timeline (timestamped), Root cause chain, What went well and poorly, Action items (owner and verification).
- Runbooks: symptom, checks, mitigation, in fenced command blocks.

## Checklist

- [ ] Severity is declared and the reason is impact.
- [ ] Mitigation was proposed before root-cause work started.
- [ ] Any production mutation was explicitly requested for that action and target; context was verified and changes ran one at a time.
- [ ] Evidence was captured before any restart or delete.
- [ ] Temporary divergences are listed for reversal.
- [ ] The postmortem names systems, not people, and every action item has an owner and a date.

## Composition / References

- [Google SRE Workbook, Incident Response](https://sre.google/workbook/incident-response/): mitigate before diagnosis, with generic mitigation tradeoffs.
- [Google SRE, Data Integrity](https://sre.google/sre-book/data-integrity/): validate recovery and protect state.
