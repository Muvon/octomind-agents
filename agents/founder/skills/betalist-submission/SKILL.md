---
name: betalist-submission
title: "Submit Your Startup to BetaList"
description: "Prepare a BetaList listing and create a draft after approval. The founder gets a private link to claim it, choose a plan and pay before editorial review."
license: Apache-2.0
compatibility: "Python 3 and network access to betalist.com for remote drafts."
capabilities: shell
rules:
  - match((?i)\b(submit|list)\s+(?:(?:my|our|this|the|a)\s+(?:product|startup|app|listing)\s+|it\s+)?(?:to|on)\s+beta\s?list\b)
  - match((?i)\b(prepare|draft|create|review|submit)\s+(?:(?:my|our|this|the|a)\s+)?beta\s?list\s+(submission|listing|draft)\b)
  - match((?i)\b(prepare|draft|create|review)\s+(?:(?:my|our|this|the|a)\s+)?(submission|listing|draft)\s+(for|on)\s+beta\s?list\b)
---

## Overview

Use the launch kit for a new startup, pre-launch or live. A local draft costs nothing; BetaList requires the founder to claim it, choose a plan and pay before editorial review. For a zero-budget launch, recommend a different channel rather than presenting BetaList as free distribution.

## Procedure

1. Prepare the JSON locally: the startup’s own HTTPS custom domain in `website_url`, the product `name`, a one-sentence `pitch` (75 characters maximum, no product name) and a plain-text `description` (700 maximum). Use only approved public assets; an icon and a screenshot are needed before payment. Omit personal contact details unless the founder explicitly includes them.
2. Show the exact payload, including any image URLs, and explain the paid review step. A request for copy stops here. Get explicit approval to send this version to BetaList and confirm there is a private way to hand back the claim link.
3. Run the bundled `create_draft.py` with the approved JSON file and one UUID as positional arguments. Keep that UUID for this creation attempt. The helper posts only to the [official Agent API](https://betalist.com/agent). On a timeout, reuse the same key from the same IP within 24 hours. Stop on a duplicate (409); never vary the domain to bypass it. For validation errors, revise the local copy and obtain approval for the revision.
4. The helper writes the claim link to a private temporary file and prints its path, not the secret. Hand the link to the founder privately, or give the same-machine founder the file path. Don't put it in a launch kit, shared chat, log or memory. Explain that the unclaimed link expires in seven days; the founder opens it, reviews or edits the draft, selects a plan and pays. Remove the temporary copy after handoff.

## Checklist

Report “draft ready to claim,” not “submitted for review,” “scheduled,” or “featured.” Payment and editorial acceptance are separate; the agent neither pays nor publishes. Do not create a draft just to test the API.
