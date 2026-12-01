---
title: Troubleshoot a password recovery email
slug: troubleshoot-password-recovery
excerpt: Follow a real reset link from a test inbox to distinguish a delivery problem from a recovery-route problem.
collection: Winkdom Auth
section: Troubleshooting
section_order: 60
order: 11
status: publish
---

## Follow the reset from start to finish

1. From a signed-out window, open the public **Forgot password** link and request a reset for a test WordPress account you control. If a challenge is enabled for password recovery, complete it there.
2. Check both Inbox and Spam for the account's reset email. If it does not arrive, verify the account address and the site's [email delivery settings](/docs/winkdom-email/). A transport acceptance result is only one part of delivery.
3. Open the reset link from the latest message. Keep the token and URL out of screenshots and support requests. If the link is stale, request a new email and follow the new link.
4. Finish the reset and verify a new sign-in in the signed-out window. If the problem is specific to one path, include the route name and exact error in your support request without sharing the password, link or verification code.
