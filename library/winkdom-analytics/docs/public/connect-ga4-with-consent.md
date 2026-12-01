---
title: Connect GA4 with consent controls
slug: connect-ga4-with-consent
excerpt: Set up the optional Google Analytics connection and verify that it respects the visitor's choice.
collection: Winkdom Analytics
section: Configuration
section_order: 30
order: 11
status: publish
---

## Enable the optional connection

1. Activate [Winkdom Cookies](/docs/winkdom-cookies/) and confirm that its built-in Google Analytics service is in **Statistics**.
2. Open **Winkdom → Analytics → Settings**. Enter the Measurement ID for your site's GA4 web stream and enable the bridge. Review local collection and retention in the same settings.
3. Use a single Google Consent Mode configuration. If another consent tool already controls it, leave that tool in charge and disable the corresponding Consent Mode writer in Winkdom Cookies.
4. In the GA4 web stream, disable History-based page changes in Enhanced measurement when using Winkdom's explicit route views. This prevents a second page-view event on the same navigation.
5. In a separate browser session, test before and after allowing Statistics. The Google tag should wait for consent. Compare that result with the site's local Analytics configuration and retained reports.
