---
title: Review and retry MCP site changes
slug: review-and-retry-site-changes
excerpt: Use current object state to avoid overwriting newer edits when a write conflicts.
collection: Winkdom MCP
section: Guides
section_order: 40
order: 11
status: publish
---

## Make a reviewed change

Keep write tools disabled in **Winkdom → MCP → Safety** for read-only work. On a staging site, enable writes and complete the confirmation only when the task needs a change.

1. Read the object in the client and review the proposed change against its current content.
2. Submit the tool call with `confirm` set to `true`. If the tool requires a modification token or fingerprint, pass the one returned by the latest read.
3. Read the result and verify it through the page, preview, or owning product. Review **Activity** for the operation outcome. Activity records operation metadata and omits credentials and content bodies.

If the client reports a conflict, read the object again. Compare the newer edit with your intended change and submit only the revised change with the fresh token. If permission is denied, check the write gate and the WordPress account's permission to edit that specific object.
