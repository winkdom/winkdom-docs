---
title: Choose canonical URLs for News and products
slug: choose-canonical-news-and-product-urls
excerpt: Test how the native page and app reader behave before changing public URL policy.
collection: Winkdom SEO
section: Guides
section_order: 40
order: 11
status: publish
---

## Select the public URL policy

Open **Winkdom → SEO → Advanced** and review the available policies for sites that serve both native WordPress pages and app reader routes.

- **Keep native URLs** gives search engines the native single as canonical. The duplicate app reader stays accessible with noindex.
- **Canonicalize to SPA** keeps the native page open and sends canonical, structured data, and sitemap discovery to the app reader.
- **Redirect to SPA** sends normal visitor requests on the native single to the normalized app reader. Preview, feed, REST, AJAX, sitemap, and POST requests keep their separate handling.

After saving, load both URLs directly as a guest and compare the final URL, canonical metadata, and the sitemap entry. Navigate to the same item from inside the app and back again to check the metadata presented after navigation. If both SEO plugins emit metadata for the same route, decide which plugin should own those tags and retest.
