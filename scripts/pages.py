#!/usr/bin/env python3
"""Make support.html and privacy.html from the Letterwise core's page text.

The text lives in one place, the core repo's src/pages/, which also builds the copies on
rickychangster.github.io/letterwise/ that the apps open. Run this after changing it there:

    python3 scripts/pages.py ../core
"""
import html
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
DESCRIPTIONS = {
    "privacy": "Letterwise has no accounts, no ads, no analytics and no tracking. What it keeps, where, and how to delete it.",
    "support": "Help with Letterwise: voice look-up, spoken words, moving your history, installing it, and how to get in touch.",
}
# Links in the core's text that point at this site become same-site links here.
SITE_URL = "https://letterwise.rickychang.com/"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    core = Path(sys.argv[1])
    template = (SITE / "scripts" / "page.html").read_text()
    for name, description in DESCRIPTIONS.items():
        body = (core / "src" / "pages" / f"{name}.html").read_text().strip()
        title = re.search(r"<h1>(.*?)</h1>", body).group(1)
        body = body.replace(f'href="{SITE_URL}#', 'href="./#').replace(f'href="{SITE_URL}"', 'href="./"')
        page = template
        for token, value in {
            "__NAME__": name,
            "__TITLE__": html.escape(title),
            "__DESCRIPTION__": html.escape(description),
            "__SUPPORT_CURRENT__": ' aria-current="page"' if name == "support" else "",
            "__PRIVACY_CURRENT__": ' aria-current="page"' if name == "privacy" else "",
            "__BODY__": body,
        }.items():
            if token not in page:
                sys.exit(f"placeholder {token} missing from scripts/page.html")
            page = page.replace(token, value)
        (SITE / f"{name}.html").write_text(page)
        print(f"wrote {name}.html")


if __name__ == "__main__":
    main()
