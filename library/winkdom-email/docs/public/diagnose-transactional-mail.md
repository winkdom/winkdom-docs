---
title: Diagnose transactional mail delivery
slug: diagnose-transactional-mail
excerpt: Use the transport result, provider evidence and recipient inbox to narrow down a failed message.
collection: Winkdom Email
section: Troubleshooting
section_order: 60
order: 11
status: publish
---

## Determine where the message stopped

1. Open **Winkdom → Email → Overview**. Confirm that the transport is enabled, the provider is configured and the From address belongs to the domain verified by SES. Review other WordPress mail plugins if more than one component is configuring the transport.
2. Open **Diagnostics** and review the most recent attempt. If the provider rejected it, verify the AWS region, SMTP credentials and sender verification. Review recipient restrictions when the SES account is in its sandbox.
3. For an accepted message, check the controlled inbox and spam folder, then review provider delivery, bounce or suppression information. An accepted diagnostic records the handoff to the transport. Inbox delivery is confirmed by the received message.

Diagnostics record the outcome, time, transport, recipient count and technical error category without saving recipients, message content or SMTP credentials. When troubleshooting a form message, compare the [Forms](/docs/winkdom-forms/) notification status with the Email diagnostic for that attempt.
