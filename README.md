# Winkdom documentation

This repository contains the public source for [Winkdom's documentation library](https://winkdom.com/docs/). Each collection owns a manifest in `library/<product>/docs/public/manifest.json` and the Markdown listed in it.

## Edit a guide

1. Edit the existing Markdown alongside its product manifest. Keep the filename, article slug, section and optional group stable when revising a published guide. They identify its source record and public URL.
2. For a new guide, add the Markdown filename to the manifest. Set the title, slug, excerpt, collection, section, section order, order and `publish` status in its front matter. Include both group fields when adding a group.
3. Use canonical `/docs/` links for links between guides. Keep drafts, deployment notes, test data and credentials in their private workspace.
4. Run `python3 tools/validate.py` and open a pull request. The **Documentation** workflow validates every pull request and every push to `main`.

## Publish to WordPress

The **Documentation** workflow sends the validated commit in a signed push event after validation succeeds on `main`. Winkdom Docs verifies the event and queues the sync. The Winkdom.com publishing adapter reads the Git tree for that specific commit and checks each downloaded file against its blob hash. The workflow is the publishing trigger for this repository. Leave native GitHub push webhooks disabled so each change queues once.

1. In **Winkdom → Docs → Automation**, enter this repository's owner and name, select `main`, and use `library` as the repository scope. Use **Test connection** and **Validate repository** to verify discovery and the proposed changes before enabling automatic publication.
2. Set `WINKDOM_DOCS_WEBHOOK_URL` to `https://winkdom.com/wp-json/winkdom-docs/v1/github/webhook` in GitHub Actions repository secrets. Set `WINKDOM_DOCS_WEBHOOK_SECRET` to the matching secret from Winkdom Docs.
3. Run **Actions → Documentation → Run workflow** on `main` with `ping` to check the connection. Use `push` to request synchronization of the current branch after validation. The site records the webhook and synchronization separately in Docs Automation.
4. Open changed guides as a guest to verify their content, canonical URL and collection. Leave deletion of missing files disabled. Handle removal of a published guide through its own review.

Both jobs run on standard GitHub-hosted Linux runners. [GitHub Actions billing](https://docs.github.com/en/actions/concepts/billing-and-usage)
