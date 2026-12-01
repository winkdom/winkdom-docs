---
title: Classify scripts and embeds found by Discovery
slug: classify-scripts-and-embeds
excerpt: Inventory technologies on representative pages and check how each optional service responds to consent.
collection: Winkdom Cookies
section: Configuration
section_order: 30
order: 10
status: publish
---

## Build a useful inventory

1. Enable Discovery in Cookies settings. While signed in as an administrator, visit pages with different integrations, such as a contact form, a video embed, a checkout or a community page. Open content that loads only after an interaction.
2. Review the Discovery inventory. Match unclassified URLs to the actual provider and check whether an existing service definition covers them. For a custom service, choose a stable ID, a visitor-facing label, the relevant category and distinctive URL fragments.
3. Test the classification in a new private browser session as a visitor. Open the browser's Network and Storage tools, decline optional services, then reload the page. Grant only the relevant category and repeat the check.

## Review missed pages

Discovery runs during administrator browsing and records visible cookie names, script URLs and iframe URLs without cookie values. Repeat the inventory after changing a tag manager, a theme or an embed. If an optional request still runs before consent, locate which component added it and verify that the URL matches the intended service definition.
