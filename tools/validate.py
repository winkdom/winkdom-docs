"""Validate the public Winkdom library before WordPress receives a push event."""

import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
PRODUCTS = {"winkdom", "winkdom-all-access"} | {
    f"winkdom-{name}"
    for name in (
        "ads", "affiliate", "analytics", "auth", "builder", "chat", "community", "cookies",
        "crm", "docs", "domains", "email", "fluentcommunity", "forms", "mcp", "media",
        "roadmap", "seo", "sites", "support",
    )
}
MANIFEST_FIELDS = {"schema", "product", "title", "collection", "version", "documents"}
REQUIRED_FIELDS = {"title", "slug", "excerpt", "collection", "section", "section_order", "order", "status"}
OPTIONAL_FIELDS = {"group", "group_order"}
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
FILENAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\.md")
VERSION = re.compile(r"[0-9]+(?:\.[0-9]+)+(?:[-+][A-Za-z0-9]+(?:[.-][A-Za-z0-9]+)*)?")
ROUTE_LABEL = re.compile(r"[A-Za-z0-9]+(?:[ -][A-Za-z0-9]+)*")
DOC_LINK = re.compile(
    r"(?:\]\(\s*<?|^[ \t]{0,3}\[[^\]\n]+\]:\s*<?|<|href\s*=\s*[\"'])"
    r"((?:(?:https?:)?//(?:www\.)?winkdom\.com)?/docs(?=[/?#\s<>\"')]|$)[^\s<>()\"']*)",
    re.IGNORECASE | re.MULTILINE,
)
PRIVATE_PATH = re.compile(
    r"(?:\b[A-Z]:[\\/](?:Users|Windows|ProgramData)[\\/]|"
    r"/(?:home|Users|root|tmp)/[^\s/]+/|\b(?:localhost|127\.0\.0\.1|0\.0\.0\.0)\b|"
    r"https?://[^/\s]+\.(?:internal|local|test|invalid)(?=[:/\s<)\"']|$))",
    re.IGNORECASE,
)
CREDENTIAL = re.compile(
    r"(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{28,}|"
    r"\bgithub_pat_[A-Za-z0-9_]{35,}|\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|"
    r"\b(?:sk|rk)_(?:test|live)_[A-Za-z0-9]{16,}|\bwhsec_[A-Za-z0-9]{16,}|"
    r"\bscl_[a-f0-9]{48}\b|\bxox[baprs]-[A-Za-z0-9-]{15,}|"
    r"\bBearer\s+[A-Za-z0-9._~+/\-]{25,}|https?://[^\s/:@]+:[^\s/@]+@)",
)


class ValidationError(ValueError):
    pass


def fail(path, reason):
    raise ValidationError(f"{path.relative_to(ROOT).as_posix()} {reason}")


def require_entries(folder, expected):
    if folder.is_symlink() or not folder.is_dir():
        fail(folder, "must be a regular directory")
    actual = {entry.name for entry in folder.iterdir()}
    if actual != expected:
        missing = ", ".join(sorted(expected - actual)) or "none"
        fail(folder, f"has unexpected or missing entries ({len(actual - expected)} unexpected, missing {missing})")


def public_text(path):
    if path.is_symlink() or not path.is_file():
        fail(path, "must be a regular file")
    try:
        value = path.read_text(encoding="utf-8", errors="strict")
    except UnicodeError:
        fail(path, "must be valid UTF-8")
    if value.startswith("\ufeff") or any(ord(char) < 32 and char not in "\n\t" for char in value):
        fail(path, "contains a byte-order mark or unsupported control character")
    if PRIVATE_PATH.search(value) or CREDENTIAL.search(value):
        fail(path, "contains a private path or credential-like value")
    return value


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate key")
    return fields


def read_manifest(path, product):
    try:
        manifest = json.loads(public_text(path), object_pairs_hook=unique_fields)
    except ValidationError:
        raise
    except ValueError:
        fail(path, "must contain valid JSON with unique keys")
    if not isinstance(manifest, dict) or set(manifest) != MANIFEST_FIELDS:
        fail(path, "must contain exactly schema, product, title, collection, version and documents")
    if type(manifest["schema"]) is not int or manifest["schema"] != 1 or manifest["product"] != product:
        fail(path, "must use schema 1 and the enclosing product slug")
    if any(not isinstance(manifest[key], str) or not manifest[key].strip() for key in ("title", "collection", "version")):
        fail(path, "must have a nonempty title, collection and version")
    if not VERSION.fullmatch(manifest["version"]):
        fail(path, "has an invalid product version")
    documents = manifest["documents"]
    if not isinstance(documents, list) or not documents or any(
        not isinstance(name, str) or not FILENAME.fullmatch(name) for name in documents
    ):
        fail(path, "must list public Markdown filenames in its own directory")
    if len(set(documents)) != len(documents):
        fail(path, "lists a document more than once")
    return manifest


def read_article(path, collection):
    text = public_text(path)
    front_matter = re.fullmatch(r"---\n(.+?)\n---\n(.*)", text, re.DOTALL)
    if not front_matter or not front_matter[2].strip():
        fail(path, "must have front matter and nonempty Markdown content")
    fields = {}
    for line in front_matter[1].splitlines():
        field = re.fullmatch(r"([a-z_]+):[ \t]*(.*)", line)
        if not field or field[1] in fields:
            fail(path, "contains invalid or duplicate front-matter fields")
        fields[field[1]] = field[2].strip(" \t\"'")
    if not REQUIRED_FIELDS <= fields.keys() or fields.keys() - REQUIRED_FIELDS - OPTIONAL_FIELDS:
        fail(path, "contains missing or unexpected front-matter fields")
    if fields["status"] != "publish" or fields["collection"] != collection:
        fail(path, "must be explicitly published in its manifest collection")
    if not fields["title"] or not fields["excerpt"] or not SLUG.fullmatch(fields["slug"]):
        fail(path, "must specify a title, an excerpt and a canonical slug")
    if bool(fields.keys() & OPTIONAL_FIELDS) and not OPTIONAL_FIELDS <= fields.keys():
        fail(path, "group and group order must be supplied together")
    order_keys = ("section_order", "order", "group_order") if "group" in fields else ("section_order", "order")
    if any(not re.fullmatch(r"[0-9]{1,9}", fields[key]) for key in order_keys):
        fail(path, "must use nonnegative integer ordering fields")
    route_labels = [fields["section"]]
    if "group" in fields:
        route_labels.append(fields["group"])
    if any(not ROUTE_LABEL.fullmatch(label) for label in route_labels):
        fail(path, "section and group labels must use letters, numbers, spaces or hyphens")
    route = "/".join(label.lower().replace(" ", "-") for label in route_labels) + f"/{fields['slug']}/"
    return route, front_matter[2]


def validate():
    library = ROOT / "library"
    require_entries(library, PRODUCTS)
    routes = {"/docs/"} | {f"/docs/{product}/" for product in PRODUCTS}
    articles = {}
    for product in sorted(PRODUCTS):
        package = library / product
        require_entries(package, {"docs"})
        require_entries(package / "docs", {"public"})
        directory = package / "docs" / "public"
        manifest = read_manifest(directory / "manifest.json", product)
        require_entries(directory, {"manifest.json", *manifest["documents"]})
        for name in manifest["documents"]:
            path = directory / name
            suffix, body = read_article(path, manifest["collection"])
            route = f"/docs/{product}/{suffix}"
            if route in routes:
                fail(path, "duplicates a canonical documentation route")
            routes.add(route)
            articles[path] = body
    for path, body in articles.items():
        for match in DOC_LINK.finditer(body):
            target = urlsplit(match[1])
            if (target.netloc and (target.scheme, target.netloc.lower()) != ("https", "winkdom.com")) or target.path not in routes:
                fail(path, "links to a noncanonical or missing documentation route")
    return len(articles)


if __name__ == "__main__":
    try:
        count = validate()
    except ValidationError as error:
        sys.exit(f"Documentation validation failed. {error}.")
    except (OSError, ValueError):
        sys.exit("Documentation validation could not read the public library.")
    print(f"Validated {count} public articles in {len(PRODUCTS)} collections.")
