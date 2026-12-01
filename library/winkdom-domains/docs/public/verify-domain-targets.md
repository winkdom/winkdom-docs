---
title: Verify a DNS target before retrying a change
slug: verify-domain-targets
excerpt: Check authoritative DNS and the original operation when a connected site has a conflict or an uncertain result.
collection: Winkdom Domains
section: Troubleshooting
section_order: 60
order: 11
status: publish
---

## Check the requested destination

1. Confirm the exact domain or subdomain, its provider account, and the intended hosting site. In the provider zone, compare the DNS record's name, type and destination with the value shown for the site.
2. If the plugin reports a conflict, review the existing record and what currently depends on it. Replace it only after confirming the change belongs to this site and that any unrelated services have their own records.
3. If an operation ended with an uncertain result, open the original operation and use its verification or reconciliation workflow. Check the authoritative zone before initiating a new change.

## Check public behavior

After the intended record appears in the provider zone, check a public DNS lookup and open the domain in a separate browser session. Allow for the previous record's cache lifetime. DNS resolution and HTTPS readiness are separate checks. For a domain attached to hosted content, also verify the destination under [Winkdom Sites](/docs/winkdom-sites/).
