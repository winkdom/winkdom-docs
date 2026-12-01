---
title: Configure form notification recipients
slug: configure-notification-recipients
excerpt: Choose inherited, custom or disabled delivery per form and verify the effective recipients with a test submission.
collection: Winkdom Forms
section: Configuration
section_order: 30
order: 10
status: publish
---

## Choose who receives a form

1. Open **Forms → Settings → Notifications** and set the shared delivery preference and recipient list. When the list is blank, Forms uses the WordPress administrator address.
2. In the individual form editor, choose **Use global settings** for forms that should follow later changes to the site-wide list. Choose **Custom recipients** for a form that always needs its own recipients, or **Disabled** when it should send no notification. Review the effective recipient source before saving.
3. Submit the public form once with synthetic data. Look up that submission in the Forms Inbox and confirm its delivery status. Have the intended recipient check that the message arrived.

The Inbox reports whether WordPress's mail transport accepted the notification. Consult [Winkdom Email](/docs/winkdom-email/) or your configured transport when the submission exists but a message is missing. Refresh the Inbox after an uncertain request before submitting a second test.
