"""Keep each page's stylesheet and script links in step with the files they load.

Every own stylesheet and script gets ``?v=<first 8 hex of MD5>`` (so a changed
file has a new address and no cached copy is reused) and
``integrity="sha384-..."`` (so the browser refuses a file that does not match).
The two are always written together.

    python tools/integrity.py           update the pages
    python tools/integrity.py --check   change nothing; exit 1 if a page is stale
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "website"

_TAG = re.compile(r'<script\b[^>]*\bsrc="[^"]*"[^>]*>|<link\b[^>]*\brel="stylesheet"[^>]*>')
_URL = re.compile(r'\b(src|href)="([^"?#]+)(?:\?[^"#]*)?"')
_INTEGRITY = re.compile(r'\s+integrity="[^"]*"')


def _stamp(tag: str, page: Path, site: Path) -> str:
    url = _URL.search(tag)
    if not url:
        raise ValueError(f"{page}: cannot read the address in {tag}")
    attr, path = url.groups()
    if path.startswith(("http:", "https:", "//")):
        raise ValueError(f"{page}: only our own files may load, not {path}")
    target = site / path.lstrip("/") if path.startswith("/") else page.parent / path
    data = target.read_bytes()
    version = hashlib.md5(data, usedforsecurity=False).hexdigest()[:8]
    digest = base64.b64encode(hashlib.sha384(data).digest()).decode("ascii")
    tag = _INTEGRITY.sub("", tag)
    return _URL.sub(
        lambda _: f'{attr}="{path}?v={version}" integrity="sha384-{digest}"', tag, count=1
    )


def update(site: Path = SITE, check: bool = False) -> list[str]:
    """Return the pages that were stale; rewrite them unless ``check`` is set."""
    stale = []
    for page in sorted(site.rglob("*.html")):
        old = page.read_bytes().decode("utf-8")
        new = _TAG.sub(lambda m: _stamp(m.group(0), page, site), old)
        if new != old:
            stale.append(page.relative_to(site).as_posix())
            if not check:
                page.write_bytes(new.encode("utf-8"))
    return stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only report stale pages")
    check = parser.parse_args().check
    stale = update(check=check)
    for name in stale:
        print(f"{'stale' if check else 'updated'}: {name}")
    if check and stale:
        print("Run: python tools/integrity.py")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
