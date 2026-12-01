---
title: Exclude utility pages from search results
slug: exclude-utility-pages-from-indexing
excerpt: Keep a utility page reachable while adding noindex and removing it from the core page sitemap.
collection: Winkdom SEO
section: Configuration
section_order: 30
order: 10
status: publish
---

## Set an exact page path

1. Open **Winkdom → SEO → Content** and find **Utility and application pages**.
2. Add the page's path, such as `/account`, on its own line. Save and open that exact page in a signed-out window. The page should still load. Inspect its indexing directive and check that WordPress's page sitemap omits the page.
3. Confirm that neighboring pages still have the intended indexing status. Matching is exact, so `/account` does not cover `/account/help`. The homepage has a separate indexing setting.

Use WordPress access controls for pages that contain private data. An indexing directive controls search discovery and leaves a public page reachable. If a page still appears in search after you verify the new directive, allow time for the search engine to revisit the URL.
