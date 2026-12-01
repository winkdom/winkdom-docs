---
title: Diagnose missing contact activity
slug: check-contact-capture
excerpt: Confirm that the original event exists and trace one missing capture without replaying unrelated history.
collection: Winkdom CRM
section: Troubleshooting
section_order: 60
order: 11
status: publish
---

## Check the source first

1. Confirm that the contact capture integration you expect is enabled. Reproduce the flow once with a test account and verify the original result in the source, such as a stored Forms submission or a ShopiChain order.
2. Search CRM for the exact email used by that event, open the contact and review the timeline. Refresh the capture observations panel to see whether CRM recorded a saved event, a skip or a problem. The panel summarizes observations and can help narrow the cause of an incomplete timeline.
3. For one eligible stored Forms response, enter its submission ID in CRM's recovery section below the contacts workspace. An administrator needs both CRM access and permission to view Forms submissions. Review the preview before requesting capture. After an interrupted operation, refresh the contact and its timeline before trying again.

CRM retains contact and timeline details in WordPress. Form answers stay in Forms. Use WordPress personal-data export for a contact request and review your site's retention policy separately.
