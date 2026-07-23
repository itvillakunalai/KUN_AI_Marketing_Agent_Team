---
name: kun-prepare-publishing
description: Prepare and validate approved KUN content for scheduled publishing, platform formatting, UTM tagging, idempotent post creation, status tracking, error recovery, and post-ID logging. Use after human approval for Facebook, Instagram, TikTok, LINE OA, YouTube, or website publishing workflows.
---

# Prepare publishing

Read risk policy, content schema, and workflow map.

1. Require exact approved content hash, approver, approval time, channel, schedule, and unexpired facts.
2. Validate platform fields, media format, CTA destination, UTM, accessibility, and disclaimer.
3. Generate platform payload and idempotency key. Never publish directly unless an authorized connector and explicit production approval are present.
4. On timeout, check post status before retrying. Never create a duplicate post.
5. Log scheduled time, actual time, post ID, content ID, API result, and failure class.

Return `READY_TO_PUBLISH`, `NEEDS_REVISION`, `BLOCKED_APPROVAL`, or `FAILED_RETRYABLE`, plus payload and audit fields.
