---
name: producthunt-submission
title: "Launch on Product Hunt: A Maker’s Checklist"
description: "Prepare your Product Hunt launch draft, review the listing and launch date, and schedule it only after the maker approves the exact submission."
license: Apache-2.0
capabilities: publish-producthunt
rules:
  - match((?i)\b(submit|list|publish|launch|schedule|reschedule)\s+(?:(?:my|our|this|the|a|an)\s+(?:developer\s+)?(?:product|tool|app|startup|listing|submission|draft|launch|sdk|cli)\s+|it\s+)?(?:on|to)\s+product\s?hunt\b)
  - match((?i)\b(prepare|draft|create|edit|update|review|submit|schedule)\s+(?:(?:my|our|this|the|a|an)\s+)?product\s?hunt\s+(submission|listing|draft|launch draft)\b)
  - match((?i)\b(prepare|draft|create|edit|update|review)\s+(?:(?:my|our|this|the|a|an)\s+)?(submission|listing|draft)\s+(for|on)\s+product\s?hunt\b)
  - match((?i)\b(create|update|edit|submit|schedule|reschedule)\b.{0,45}\b(my|our)\b.{0,25}\bproduct\s?hunt\b.{0,20}\b(draft|launch|submission)\b)
  - match((?i)\b(submit|schedule|reschedule)\b.{0,35}\b(launch|draft)\b.{0,25}\b(on|to)\s+product\s?hunt\b)
---

## Overview

Manage the maker's launch in Product Hunt, not a local copywriting draft. A launch plan, channel comparison or request to write copy does not authorize an account change.

## Procedure

1. Reuse the launch kit: canonical URL, tagline, description, makers, gallery assets, first comment and preferred launch day. Check current composer limits; flag anything missing. A request to prepare a submission stops at a local preview unless the maker asks to work in the account. Confirm which product and account draft the user wants changed. Check launch context and existing drafts before creating one. If sign-in is unavailable, provide local draft copy instead.
2. Apply only requested draft changes. Use the current revision when updating, and reuse the operation's idempotency key on retry.
3. For a submission request, obtain the submission preview without a confirmation token. Show the exact content, launch date or unscheduled status, and side effects including notifications. Wait for explicit approval of that preview before confirming it; if the token expires or the draft changes, preview again.

## Checklist

Report the actual draft or submission status. A preview, a local draft and a scheduled launch are different outcomes. No ads, paid placement or feedback submission.
