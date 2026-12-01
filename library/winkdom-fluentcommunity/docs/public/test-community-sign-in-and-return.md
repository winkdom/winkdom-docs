---
title: Test community sign-in and return navigation
slug: test-community-sign-in-and-return
excerpt: Confirm an approved sign-in returns members to the intended FluentCommunity destination.
collection: Winkdom FluentCommunity
section: Troubleshooting
section_order: 60
order: 11
status: publish
---

## Test with a real member role

1. Confirm that FluentCommunity, the adapter and [Winkdom Auth](/docs/winkdom-auth/) are active. Open a private portal destination as a signed-out visitor and follow the sign-in link.
2. Check that the login opens the site's configured Auth login page. Sign in with a test member and check the final destination. Use a destination that this member is allowed to see.
3. Try the same destination with a lower-access test account. Confirm that FluentCommunity still applies its own space or portal permissions after sign-in. Repeat on mobile and from a direct link as well as an in-portal link.

If the login page is wrong, review the Auth login destination and the community's configured routes. If login succeeds but the page is restricted, verify the member's native portal or space membership before changing the integration. Use the original same-site link for the return test.
