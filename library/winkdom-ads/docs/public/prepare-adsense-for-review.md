---
title: Prepare a site for AdSense review
slug: prepare-adsense-for-review
excerpt: Verify that WordPress serves your publisher configuration while ad serving is paused.
collection: Winkdom Ads
section: Configuration
section_order: 30
order: 10
status: publish
---

## Set up the publisher connection

1. Open **Winkdom Ads → Provider** and choose Google AdSense. Enter your public publisher ID from AdSense.
2. Select **Review / paused** and save. This mode publishes the configured verification metadata and ads.txt record without loading the AdSense script or rendering ad placements.
3. If Winkdom Ads manages ads.txt for your site, open `/ads.txt` on your site's public domain. Confirm that the response contains the expected publisher record. An existing physical file or edge cache can serve different content from the saved WordPress setting.
4. Check the site status in AdSense. **ID format valid** in Winkdom confirms the identifier's shape. Google determines site approval.

After approval, configure an AdSense ad unit for a supported placement and test the public page with [consent settings](/docs/winkdom-cookies/) applied. Avoid clicking live ads during testing.
