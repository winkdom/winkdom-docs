---
title: Review and roll back guide changes
slug: review-and-roll-back-guide-changes
excerpt: Check documentation changes before publishing and restore an earlier version of a guide without moving its URL.
collection: Winkdom Docs
section: Configuration
section_order: 30
order: 20
status: publish
---

## Review a change before merging

1. Compare the updated guide with the product behavior it describes. Check button labels, permission requirements and links from nearby articles.
2. Keep the existing Markdown filename, slug, section and group when editing a published article. Its public address includes the section and any group.
3. If repository validation is required, review its result before merging. After merge, check the latest synchronization in **Winkdom → Docs → Automation**. Open the public article and its collection while signed out.

## Restore the previous text

If the guide needs an immediate correction, restore the previous Markdown in a new commit on the configured branch. Preserve any unrelated edits in the same commit or manifest. When the publisher finishes, check the existing article URL and verify the restored heading or instructions while signed out.

To remove a published article, check what links to it and review the WordPress article separately. A repository file removal leaves the existing article in place when automatic deletion is disabled.
