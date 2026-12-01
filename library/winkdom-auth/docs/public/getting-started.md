---
title: Configure sign-in and account security
slug: getting-started
excerpt: Set up WordPress sign-in routes and test the account recovery and protection options you enable.
collection: Winkdom Auth
section: Getting Started
section_order: 10
order: 10
status: publish
---

Set up WordPress sign-in routes and test the account recovery and protection options you enable.

## Prepare sign-in

1. Open Auth settings after activation and review the configured sign-in, registration, and password recovery routes.
2. Check that WordPress account email works before testing recovery. Use [Email](/docs/winkdom-email/) if your site needs a configured delivery provider.
3. Enable additional protection only after you configure its required provider and confirm you can still access WordPress administration.
4. Test sign-in and recovery as a test account in a private browser window. Keep an existing administrator session available while doing this.

If your site uses FluentCommunity, test the login handoff with its own member pages. Auth Pro adds a sign-in protection settings audit.

## Guest checkout with ShopiChain

A first-time buyer can start checkout signed out. The buyer confirms the code sent to their email, sets a password and continues with the same cart. Existing members sign in and return to checkout. The payment step follows separately. After a successful license purchase, the buyer can open **Account → Downloads**.
