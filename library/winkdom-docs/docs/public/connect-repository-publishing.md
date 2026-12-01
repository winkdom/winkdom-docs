---
title: Connect a repository for automatic publishing
slug: connect-repository-publishing
excerpt: Configure a documentation repository, preview its changes and verify a single automatic publishing trigger.
collection: Winkdom Docs
section: Configuration
section_order: 30
order: 10
status: publish
---

## Preview a repository safely

1. Keep reader-facing Markdown under each product's `docs/public/` directory and list each article in its `manifest.json`. Keep internal notes and credentials outside the publishing source.
2. In **Winkdom → Docs → Automation**, enter the GitHub owner, repository and branch. Use a scope only when you want to scan a specific directory. Select **Test connection**, then **Validate repository** to see expected creates, updates and unchanged documents before writing.
3. Compare the preview with your current library. If existing WordPress articles appear as creates, resolve their repository ownership and article paths before the first sync. Leave removal of missing documents disabled while moving or adopting content.

## Turn on one publishing trigger

Use the native GitHub push webhook or a GitHub Actions publisher that sends the signed event after validation. Configure the copied webhook URL and matching secret, then verify the signed ping. Confirm that an approved push on the configured branch queues a sync and that the latest synchronization reports success. Open the affected article as a guest to verify its canonical URL and content.

## Recover from a failed sync

In **Winkdom → Docs → Automation**, check the latest synchronization attempt even if the webhook was accepted. If GitHub reports a rate limit, wait for the limit to reset before using **Sync repository**. For a manifest or Markdown error, fix the reported file on the configured branch before retrying.
