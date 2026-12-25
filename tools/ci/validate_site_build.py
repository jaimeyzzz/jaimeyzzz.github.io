#!/usr/bin/env python3

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "_site"


def fail(message):
    print(f"Build validation failed: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    private = {
        "_drafts", "research", ".secrets", ".preview", ".blog_preview",
        ".agent-workflow.json", "reading-plan.json", "_archive", "tools",
        ".agent_image_originals", ".agent_image_previews",
    }
    leaked = sorted(p.name for p in SITE.iterdir() if p.name in private)
    if leaked:
        fail(f"private or development files in site: {leaked}")
    blog = SITE / "blog/index.html"
    if not blog.is_file():
        fail("blog index is missing")
    links = re.findall(r'href="(/\d{4}/\d{2}/\d{2}/[^"]+\.html)"', blog.read_text(encoding="utf-8"))
    published = {"/" + p.relative_to(SITE).as_posix() for p in SITE.glob("????/??/??/*.html")}
    sources = {"/" + p.stem.replace("-", "/", 3) + ".html" for p in (ROOT / "_posts").glob("*.md")}
    if published - sources:
        fail(f"unexpected article pages: {sorted(published - sources)}")
    if not published or sorted(links) != sorted(published):
        fail("blog must link to each built article exactly once")

    index = SITE / "index.html"
    stylesheet = SITE / "assets/css/style.css"
    if not index.is_file():
        fail("_site/index.html is missing")
    if not stylesheet.is_file():
        fail("homepage stylesheet is missing")

    html = index.read_text(encoding="utf-8")
    css = stylesheet.read_text(encoding="utf-8")
    if len(css) < 10_000:
        fail(f"homepage stylesheet is unexpectedly small ({len(css)} bytes)")
    for selector in (".wrap", ".hero", ".showcase", ".pubs"):
        if selector not in css:
            fail(f"required selector {selector} is missing")
    if 'href="./assets/css/style.css"' not in html:
        fail("homepage does not reference its stylesheet")
    if re.search(r'<meta (?:property="og:image"|name="twitter:image") content="http:', html):
        fail("social preview image is not HTTPS")

    print(f"Build validation passed: {len(css)} CSS bytes and required selectors found.")


if __name__ == "__main__":
    main()
