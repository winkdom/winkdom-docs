"""Send the native Winkdom Docs webhook after repository validation."""

import argparse
import hashlib
import hmac
import json
import os
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener


ENDPOINT = "https://winkdom.com/wp-json/winkdom-docs/v1/github/webhook"
DEFAULT_REF = "refs/heads/main"
REPOSITORY_NAME = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
COMMIT = re.compile(r"[a-f0-9]{40}")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def main(event):
    endpoint = os.environ.get("WINKDOM_DOCS_WEBHOOK_URL", "")
    secret = os.environ.get("WINKDOM_DOCS_WEBHOOK_SECRET", "")
    if not endpoint and not secret:
        print("Publishing is disabled until both Winkdom Docs repository secrets are configured.")
        return
    if endpoint != ENDPOINT or not 32 <= len(secret) <= 256:
        sys.exit("Publishing requires the exact Winkdom Docs HTTPS endpoint and a valid signing secret.")
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    ref = os.environ.get("GITHUB_REF", "")
    if not REPOSITORY_NAME.fullmatch(repository) or ref != DEFAULT_REF:
        sys.exit("Publishing requires the validated repository's main branch.")

    payload = {"zen": "Winkdom Docs connection check"}
    if event == "push":
        commit = os.environ.get("GITHUB_SHA", "")
        run = os.environ.get("GITHUB_RUN_NUMBER", "")
        if not COMMIT.fullmatch(commit) or not re.fullmatch(r"[1-9][0-9]{0,9}", run):
            sys.exit("Publishing requires the validated commit and workflow run number.")
        payload = {"repository": {"full_name": repository}, "ref": ref, "after": commit, "run_number": int(run)}
    body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    signature = hmac.new(secret.encode("utf-8"), body, hashlib.sha256).hexdigest()
    request = Request(
        endpoint,
        data=body,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Winkdom Docs automated publisher",
            "X-GitHub-Event": event,
            "X-Hub-Signature-256": "sha256=" + signature,
        },
        method="POST",
    )
    try:
        with build_opener(NoRedirect()).open(request, timeout=20) as response:
            status = response.status
            result = json.loads(response.read(4096))
    except HTTPError as error:
        sys.exit(f"Winkdom Docs rejected the webhook (HTTP {error.code}).")
    except (URLError, OSError, ValueError):
        sys.exit("Unable to verify the response from the Winkdom Docs webhook.")

    if isinstance(result, dict):
        if event == "ping" and status == 200 and result.get("ok") is True and result.get("event") == "ping":
            print("Winkdom Docs verified the signed ping.")
            return
        if event == "push" and status == 202 and result.get("ok") is True and result.get("queued") is True:
            print("Winkdom Docs accepted the signed push and queued synchronization.")
            return
    sys.exit("Winkdom Docs did not confirm the requested webhook event.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("event", choices=("ping", "push"))
    main(parser.parse_args().event)
