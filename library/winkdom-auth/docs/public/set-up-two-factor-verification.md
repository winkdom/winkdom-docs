---
title: Set up two-factor verification
slug: set-up-two-factor-verification
excerpt: Choose an email code or authenticator app and test the full sign-in before inviting members.
collection: Winkdom Auth
section: Configuration
section_order: 30
order: 10
status: publish
---

## Choose a second sign-in step

1. Open **Winkdom → Auth → Security**. Under **Two-factor verification**, choose **Email code** or **Authenticator app**. Choose one method for the site.
2. For Email code, verify [WordPress email delivery](/docs/winkdom-email/) first. Use a test account and complete sign-in with a code from its inbox.
3. For Authenticator app, sign in with a test account, open **Account security** and choose **Set up authenticator**. Open the app link or enter the setup key, then confirm the current six-digit code. Save the one-time recovery codes in a secure place.
4. Keep an existing administrator session available. Test a new sign-in in a private window, including the second step and the final destination.

Use the configured account recovery process if a member loses access. Administrators can reset an enrollment when appropriate. Auth keeps authenticator secrets and recovery codes private.
