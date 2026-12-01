---
title: Verify Support notifications and email replies
slug: verify-support-notifications
excerpt: Check outbound notifications separately from the optional inbound reply setup.
collection: Winkdom Support
section: Troubleshooting
section_order: 60
order: 11
status: publish
---

## Check outgoing messages

Open **Support requests → Settings** and review the launch readiness entries. Save a valid staff address before enabling notifications. Use the available delivery test or a test request to verify that the expected notification arrives. The ticket conversation is the source of truth for the reply. The outgoing notification omits the ticket body and private purchase details.

If the ticket is visible in the queue but the inbox is empty, check both notification settings and the delivery status of the site's mail transport. Check spam and confirm the saved destination. Review the diagnostic outcome before sending another test.

## Check optional replies by email

Inbound email requires a separately configured receiving address and signing secret. Reply using the ticket-specific Reply-To address from the latest notification and the WordPress account email that owns the ticket. If you recently rotated the inbound signing secret, use a fresh notification. Continue through the signed-in conversation if the inbound setup is unavailable.
