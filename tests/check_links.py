#!/usr/bin/env python3
"""Check portfolio page links offline: python3 tests/check_links.py [site-root]."""

import posixpath
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


PAGES = ("index.html", "about.html", "experience.html", "projects.html", "contact.html")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.duplicates = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        line = self.getpos()[0]
        for name, value in attrs:
            if name == "id" and value is not None:
                if value in self.ids:
                    self.duplicates.append((line, value))
                self.ids.add(value)
            elif name == "href" and value is not None:
                self.links.append((line, value))


def check_links(root):
    pages = {}
    errors = []
    for name in PAGES:
        parser = PageParser()
        try:
            parser.feed((root / name).read_text(encoding="utf-8"))
            parser.close()
        except (OSError, UnicodeError) as exc:
            errors.append(f"{name}: cannot read page: {exc}")
            continue
        pages[name] = parser
        for line, value in parser.duplicates:
            errors.append(f"{name}:{line}: duplicate id {value!r}")

    for name, parser in pages.items():
        for line, href in parser.links:
            try:
                url = urlsplit(href)
            except ValueError:
                errors.append(f"{name}:{line}: invalid URL {href!r}")
                continue
            if url.scheme or url.netloc:
                continue
            path = unquote(url.path)
            if path and Path(path).suffix.lower() not in ("", ".html", ".htm"):
                continue
            if path:
                if path.endswith("/"):
                    path += "index.html"
                if path.startswith("/"):
                    target = posixpath.normpath(path.lstrip("/"))
                else:
                    target = posixpath.normpath(posixpath.join(posixpath.dirname(name), path))
            else:
                target = name
            if target not in pages:
                errors.append(f"{name}:{line}: missing page for {href!r}")
            elif url.fragment and unquote(url.fragment) not in pages[target].ids:
                errors.append(f"{name}:{line}: missing fragment for {href!r}")

    return errors


def main():
    if len(sys.argv) > 2:
        print(f"Usage: {sys.argv[0]} [site-root]", file=sys.stderr)
        return 2
    root = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parent.parent
    errors = check_links(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {len(PAGES)} pages: no link or ID errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
