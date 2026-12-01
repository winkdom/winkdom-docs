---
title: Review a delayed or failed site publication
slug: recover-a-page-publication
excerpt: Follow an existing publication job and determine when to retry or review the target again.
collection: Winkdom Sites
section: Troubleshooting
section_order: 60
order: 10
status: publish
---

## Read the current job status

Return to the publication flow for the same project and destination. Use the existing job as your reference before trying a new submission. **Waiting to publish** means the job is queued, while **Publishing page** means that a worker is processing it. **Publishing will retry** signals a temporary failure. Leave the existing job in place while it waits for the scheduled retry.

If the status is **Publication needs attention**, check the displayed reason and review the target page again. A changed destination or newer page edit requires a fresh review before another submission. Terminal failures cannot be revived with the delayed-retry control.

If jobs remain queued or scheduled retries stop, ask the WordPress administrator to check that scheduled tasks are running and that the site's configured connection is still ready. Confirm success by opening the resulting public page at its intended address.
