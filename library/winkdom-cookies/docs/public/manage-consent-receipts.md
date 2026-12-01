---
title: Manage consent receipts and their retention
slug: manage-consent-receipts
excerpt: Choose what historical evidence to keep and verify how the WordPress privacy tools handle it.
collection: Winkdom Cookies
section: Guides
section_order: 40
order: 11
status: publish
---

## Decide whether to retain receipts

1. In Cookies settings, review the policy URL and the policy version that will identify completed choices. If optional receipt storage is appropriate for your site, enable it and set the retention window.
2. Make a choice while signed out and another with a test account. Check that the receipt total rises. Receipts capture the selected categories and services, the policy version, the interaction source and the time. A receipt can also contain the WordPress user ID for a signed-in visitor.
3. For account-linked evidence, use WordPress **Tools → Export Personal Data** to verify the relevant entries for the test account. Confirm that your site scheduler runs the receipt cleanup job.

## Explain what the evidence records

Receipts retain historical choices without IP addresses, user agents or browser fingerprints. An anonymous receipt has no named account. If an integration requires current consent, verify it through that integration and the visitor's current choice. Historical evidence can outlast the choice it records.
