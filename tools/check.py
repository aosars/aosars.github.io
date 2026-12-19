"""Check portal output offline against the bilingual catalog and the asset list."""

from argparse import ArgumentParser
from html.parser import HTMLParser

import build

# Keep these obligations independent of the list used by the copier.
REQUIRED_NOTICES = {"brand/LICENSE.txt", "github/NOTICE.txt"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.ids = set()
        self.topics = []
        self.switches = []
        self.lang = None
        self.resources = set()
        self.card_titles = []
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for name in ("href", "src"):
            if name in attrs:
                self.links.add(attrs[name])
        if tag == "a" and "hreflang" in attrs:
            self.switches.append((attrs["hreflang"], attrs.get("lang"), attrs.get("href")))
        if tag == "a" and "data-search" in attrs:
            self.topics.append((attrs.get("href"), attrs["data-search"]))
        if tag == "script" and "defer" in attrs:
            self.resources.add(("script", attrs.get("src")))
        elif tag == "link":
            self.resources.add((attrs.get("rel"), attrs.get("href")))
        elif tag in ("img", "image"):
            self.resources.add(("image", attrs.get("src" if tag == "img" else "href")))
        elif tag == "h3":
            self.in_title = True
            self.card_titles.append("")

    def handle_data(self, data):
        if self.in_title:
            self.card_titles[-1] += data

    def handle_endtag(self, tag):
        if tag == "h3":
            self.in_title = False


def check(zh, preview):
    folder, lang, other, target = ("zh/", "zh-CN", "en", "/") if zh else ("", "en", "zh-CN", "/zh/")
    page = Page()
    page.feed((build.SITE / folder / "index.html").read_text(encoding="utf-8"))
    if page.lang != lang or page.switches != [(other, other, target)]:
        raise SystemExit(f"{lang}: check the page language and language switch: {page.switches}")
    if page.card_titles != [cn if zh else en for _, _, en, cn, *_ in build.CARDS]:
        raise SystemExit(f"{lang}: check translated card titles")

    required = {
        ("script", "/assets/site.js"),
        ("stylesheet", "/assets/site.css"),
        ("icon", "/assets/brand/aosar-mark-color.svg"),
        ("image", "/assets/brand/aosar-color.svg"),
        ("image", "/assets/brand/aosar-dark.svg"),
    }
    if missing := required - page.resources:
        raise SystemExit(f"{lang}: missing page resources: {sorted(missing)}")

    # Compare each edition with the catalog, not just with the other edition.
    base = (build.PREVIEW_ORIGIN if preview else "") + build.CLASSIC
    expected = {}
    for _, path, en, cn, *_ in build.CARDS + build.REFERENCE:
        expected[base + folder + path] = f"{en} {cn}"
    for path, en, cn in build.MORE:
        expected[base + folder + path] = f"{en} {cn}"
    expected[base + "coverage/"] = " ".join(build.COVERAGE)
    suffix = ".zh-CN.md" if zh else ".md"
    for _, path, en, cn in build.PROJECT:
        expected[f"{build.GITHUB}/aosar/blob/main/{path}{suffix}"] = f"{en} {cn}"

    allowed = {"/", "/zh/", build.GITHUB, build.GITHUB + "/aosars.github.io", *expected}
    for href, terms in page.topics:
        if expected.pop(href, None) != terms or not terms:
            raise SystemExit(f"{lang}: unexpected or duplicate topic: {href} ({terms})")
    if expected:
        raise SystemExit(f"{lang}: missing topics: {sorted(expected)}")

    allowed.update("/assets/" + asset for asset in build.ASSETS)
    allowed.update("#" + name for name in page.ids)
    if unknown := page.links - allowed:
        raise SystemExit(f"{lang}: unexpected links: {unknown}")
    print(f"{lang}: {len(page.topics)} topics")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Expect preview URLs")
    args = parser.parse_args()
    if missing := REQUIRED_NOTICES.difference(build.ASSETS):
        raise SystemExit(f"Required notices missing from ASSETS: {sorted(missing)}")
    for asset in build.ASSETS:
        output = build.SITE / "assets" / asset
        if (
            not output.is_file()
            or not output.stat().st_size
            or output.read_bytes() != (build.ROOT / "assets" / asset).read_bytes()
        ):
            raise SystemExit(f"Missing or outdated asset: {asset}")
    for zh in (False, True):
        check(zh, args.preview)
