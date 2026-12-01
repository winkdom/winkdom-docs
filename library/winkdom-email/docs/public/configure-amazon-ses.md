---
title: Configure Amazon SES SMTP for WordPress
slug: configure-amazon-ses
excerpt: Match the verified sender, AWS region and dedicated SMTP credentials before enabling the transport.
collection: Winkdom Email
section: Configuration
section_order: 30
order: 10
status: publish
---

## Verify and connect the sender

1. In Amazon SES, verify your sending domain in the region you intend to use. Publish the exact DNS records SES provides and wait for the domain verification to succeed. Keep the existing inbound mailbox records for your mail provider.
2. Create dedicated SES SMTP credentials for this WordPress site. In **Winkdom → Email → Transport**, choose the matching SES region and SMTP encryption setting. STARTTLS on port 587 is the default. Enter the SMTP username and password from that region.
3. In **Sender**, set your verified From address and sender name. Enable **Use this sender for all WordPress email** when the same authorized identity should send mail from every workflow. Enable Winkdom Email and save.
4. Open **Diagnostics** and send a single test to an inbox you control. Check the actual message and its From address. SES sandbox accounts can send to verified recipients and the AWS mailbox simulator.

Leaving the saved password field blank preserves the configured credential. A replacement credential needs a fresh test delivery.
