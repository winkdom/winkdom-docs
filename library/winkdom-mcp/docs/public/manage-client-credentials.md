---
title: Manage MCP client credentials
slug: manage-client-credentials
excerpt: Give each external client a revocable credential and diagnose connection problems.
collection: Winkdom MCP
section: Configuration
section_order: 30
order: 10
status: publish
---

## Connect and verify one client

1. Open **Winkdom → MCP → Connection** and copy your site's HTTPS endpoint.
2. In your WordPress user profile, create an Application Password for the administrator account the client will use. Give it a name that identifies the client, then store it in the client's credential manager. Use the WordPress username and that Application Password for HTTP Basic authentication.
3. Run the client's tool discovery and compare its results with **Winkdom → MCP → Tools**. Each active product contributes its own tools. For example, Builder tools require the Builder provider to be active.

## Replace a credential

Create a new Application Password, update that client's connection, and repeat tool discovery. Revoke the old password in the WordPress profile after the replacement works. Revoke it immediately if it was exposed.

If authentication fails, compare the exact endpoint and account username with the client configuration. If authentication works but a tool is absent, check the plugin that provides the tool before rotating the credential.
