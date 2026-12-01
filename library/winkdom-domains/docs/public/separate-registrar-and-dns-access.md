---
title: Set up separate registrar and DNS access
slug: separate-registrar-and-dns-access
excerpt: Use the provider connection that matches the operation and verify each permission independently.
collection: Winkdom Domains
section: Configuration
section_order: 30
order: 10
status: publish
---

## Choose the connection you need

1. For an existing domain, establish which Cloudflare account owns the zone and what permission is needed to read or edit its DNS records. For a site that also offers domain purchases, configure the separate Registrar connection.
2. For purchase testing, use the seller's matching sandbox Registrar credentials and payment sandbox. Save the settings and run the access check with purchasing still disabled. The check verifies the configured provider access. Verify checkout and hosting fulfillment separately.
3. For purchased domains that will attach to hosting, configure and check the purchased-domain DNS connection. Give it access to the relevant zones in that account. Test one intentionally selected domain and review the expected DNS record before enabling the broader flow.

Keep tokens scoped to their operation. When replacing a token, use the expiry of the new token from Cloudflare and run the corresponding check again. Record which provider account and environment own the connection without storing token values in operational notes.
