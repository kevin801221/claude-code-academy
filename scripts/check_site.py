#!/usr/bin/env python3
"""Check the buildless Academy site using Python's standard library and Node.

Runs offline. External URLs need a separate live check. Hash routes in the
existing interactive pages are validated against their embedded content data;
ordinary pages (including labs.html) must have real HTML anchor IDs.
"""

from __future__ import annotations

import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET


SITE = "https://kevin801221.github.io/claude-code-academy/"
SITE_URL = urlsplit(SITE)
EXECUTABLE_SCRIPT_TYPES = {"", "module", "text/javascript", "application/javascript"}


class Page(HTMLParser):
    def __init__(self, path: Path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.source = path.read_text(encoding="utf-8")
        self.ids: list[str] = []
        self.links: list[tuple[str, int]] = []
        self.scripts: list[tuple[str, str, int]] = []
        self._script: tuple[str, int] | None = None
        self._chunks: list[str] = []
        self.feed(self.source)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        for attribute in ("href", "src", "poster"):
            if attrs.get(attribute):
                self.links.append((attrs[attribute], self.getpos()[0]))
        if tag == "script" and not attrs.get("src"):
            self._script = (attrs.get("type", "").lower(), self.getpos()[0])
            self._chunks = []

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data):
        if self._script is not None:
            self._chunks.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._script is not None:
            kind, line = self._script
            self.scripts.append((kind, "".join(self._chunks), line))
            self._script = None
            self._chunks = []


def embedded_json(source: str, name: str):
    match = re.search(r"\bconst\s+" + re.escape(name) + r"\s*=\s*", source)
    if not match:
        raise ValueError(f"Missing embedded content constant {name}")
    return json.JSONDecoder().raw_decode(source[match.end():])[0]


def nested_ids(value):
    if isinstance(value, dict):
        if isinstance(value.get("id"), str):
            yield value["id"]
        for child in value.values():
            yield from nested_ids(child)
    elif isinstance(value, list):
        for child in value:
            yield from nested_ids(child)


def valid_anchors(page: Page) -> set[str]:
    anchors = set(page.ids)
    # Some older modules insert literal HTML at runtime (e.g. memory.html#p1).
    # Only literal IDs are accepted; dynamic expressions are handled below.
    for _, script, _ in page.scripts:
        anchors.update(re.findall(r'\bid=["\']([A-Za-z][\w:.-]*)["\']', script))
    if page.path.name == "tips.html":
        anchors.add("c-start")
        for group in embedded_json(page.source, "DATA"):
            anchors.add("c-" + group["id"])
            anchors.update(f"t-{group['id']}-{tip['n']}" for tip in group["tips"])
    elif page.path.name == "workflows.html":
        anchors.update(item["id"] for item in embedded_json(page.source, "WF"))
    elif page.path.name == "reference.html":
        anchors.update(nested_ids(embedded_json(page.source, "DATA")))
        anchors.update({"commands", "flags", "fields", "builtins"})
    elif page.path.name == "start.html":
        data = embedded_json(page.source, "DATA")
        anchors.update("day0-" + key for key in data["day0"]["os"])
        anchors.update("day1-" + item["id"] for item in data["day1"]["lessons"])
    elif page.path.name == "demos.html":
        # DEMOS contains JS comments and single quotes; EXTRA is JSON. Both
        # declare a literal id which the hash router uses to choose the demo.
        anchors.update(re.findall(r"(?:\bid|\"id\")\s*:\s*['\"]([\w-]+)['\"]", page.source))
    return anchors


def resolve_local(root: Path, source: Path, url: str) -> tuple[Path, str] | None:
    parsed = urlsplit(url)
    if parsed.scheme or parsed.netloc:
        if parsed.scheme not in {"https", "http"} or parsed.netloc != SITE_URL.netloc:
            return None
        if not parsed.path.startswith(SITE_URL.path):
            return None  # Another repository on the same GitHub Pages host.
        path = root / unquote(parsed.path[len(SITE_URL.path):])
    elif parsed.path.startswith("/"):
        if not parsed.path.startswith(SITE_URL.path):
            raise ValueError(f"Root-relative URL escapes the Pages project: {url}")
        path = root / unquote(parsed.path[len(SITE_URL.path):])
    elif parsed.path:
        path = source.parent / unquote(parsed.path)
    else:
        path = source
    path = path.resolve()
    if not path.is_relative_to(root):
        raise ValueError(f"Local URL escapes the repository: {url}")
    if path.is_dir():
        path /= "index.html"
    return path, unquote(parsed.fragment)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    node = shutil.which("node")
    if not node:
        print("ERROR: Node.js is required for JavaScript syntax checks.", file=sys.stderr)
        return 1

    errors: list[str] = []
    pages: dict[Path, Page] = {}
    anchors: dict[Path, set[str]] = {}
    for path in sorted(root.glob("*.html")):
        try:
            page = Page(path)
            pages[path] = page
            anchors[path] = valid_anchors(page)
            for value, count in Counter(page.ids).items():
                if count > 1:
                    errors.append(f"{path.name}: duplicate HTML id {value!r} ({count} copies)")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            errors.append(f"{path.name}: {exc}")
    if not pages:
        errors.append("No root-level HTML pages found.")

    links_checked = 0

    def check_url(source: Path, url: str, context: str):
        nonlocal links_checked
        try:
            result = resolve_local(root, source, url)
        except ValueError as exc:
            errors.append(f"{context}: {exc}")
            return
        if result is None:
            return
        target, fragment = result
        links_checked += 1
        if not target.is_file():
            errors.append(f"{context}: missing local file for {url!r}")
        elif fragment and target.suffix == ".html" and fragment not in anchors.get(target, set()):
            errors.append(f"{context}: missing HTML anchor or data-backed route for {url!r}")

    for path, page in pages.items():
        for url, line in page.links:
            check_url(path, url, f"{path.name}:{line}")

    scripts_checked = 0
    with tempfile.TemporaryDirectory(prefix="academy-check-") as temp:
        for path, page in pages.items():
            for index, (kind, code, line) in enumerate(page.scripts):
                if kind not in EXECUTABLE_SCRIPT_TYPES:
                    if kind in {"application/json", "application/ld+json"}:
                        try:
                            json.loads(code)
                        except ValueError as exc:
                            errors.append(f"{path.name}:{line}: invalid JSON script: {exc}")
                    continue
                suffix = ".mjs" if kind == "module" else ".js"
                js_path = Path(temp) / f"{path.stem}-{index}{suffix}"
                js_path.write_text(code, encoding="utf-8")
                result = subprocess.run([node, "--check", str(js_path)], capture_output=True, text=True)
                scripts_checked += 1
                if result.returncode:
                    errors.append(f"{path.name}:{line}: JavaScript syntax error\n{result.stderr.strip()}")
        for js_path in sorted(root.glob("*.js")):
            result = subprocess.run([node, "--check", str(js_path)], capture_output=True, text=True)
            scripts_checked += 1
            if result.returncode:
                errors.append(f"{js_path.name}: JavaScript syntax error\n{result.stderr.strip()}")

    search_count = 0
    try:
        source = (root / "search-index.js").read_text(encoding="utf-8")
        match = re.search(r"window\.CC_INDEX\s*=\s*", source)
        if not match:
            raise ValueError("Missing window.CC_INDEX assignment")
        data = json.JSONDecoder().raw_decode(source[match.end():])[0]
        for row in data["items"]:
            if not isinstance(row, list) or len(row) < 4 or not isinstance(row[3], str):
                raise ValueError("Search items must have a string URL in column 4")
            check_url(root / "index.html", row[3], f"search-index.js: {row[1]}")
            search_count += 1
        for group in data.get("map", []):
            for row in group["items"]:
                check_url(root / "index.html", row[3], f"search-index.js map: {group['name']}")
        for row in data.get("daily", []):
            check_url(root / "index.html", row[3], f"search-index.js daily: {row[0]}")
    except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
        errors.append(f"search-index.js: {exc}")

    try:
        sitemap = ET.parse(root / "sitemap.xml")
        entries = sitemap.findall("{*}url/{*}loc")
        urls = [entry.text or "" for entry in entries]
        if len(set(urls)) != len(urls):
            errors.append("sitemap.xml: duplicate URL entries")
        listed = set()
        for url in urls:
            if not url.startswith(SITE):
                errors.append(f"sitemap.xml: unexpected site URL {url!r}")
                continue
            check_url(root / "index.html", url, "sitemap.xml")
            resolved = resolve_local(root, root / "index.html", url)
            if resolved:
                listed.add(resolved[0])
        for page in pages:
            if page.name != "404.html" and page not in listed:
                errors.append(f"sitemap.xml: missing public page {page.name}")
    except (OSError, ET.ParseError, ValueError) as exc:
        errors.append(f"sitemap.xml: {exc}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAIL: {len(errors)} issue(s).", file=sys.stderr)
        return 1
    print(f"PASS: {len(pages)} HTML pages, {scripts_checked} JavaScript blocks/files, "
          f"{links_checked} local references, {search_count} search entries; sitemap complete.")
    print("External URLs and browser behavior are not tested by this offline check.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
