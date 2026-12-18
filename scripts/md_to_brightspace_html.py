"""Convert a markdown page to an HTML fragment for the Brightspace editor.

The Brightspace content editor takes HTML, not markdown. This script writes an
HTML fragment (no <html> or <head>) to paste into the editor's source code
view. It makes four changes after the markdown conversion:

1. Removes HTML comments, so notes to the instructor never reach students.
2. Gives every link outside Brightspace target="_blank" rel="noopener".
   Brightspace shows a page inside a frame, and sites such as Colab and
   YouTube refuse to load in a frame.
3. Adds inline borders to tables. Brightspace does not load outside style
   sheets, so styles are written on each element.
4. Marks table header cells with scope="col" for screen readers.

Usage:
    uv run --with markdown python scripts/md_to_brightspace_html.py brightspace/assignment_page_template.md
The fragment is written next to the input, with the extension .html.
"""

import argparse
import re
from pathlib import Path
from urllib.parse import urlparse

import markdown

BRIGHTSPACE_HOST = "brightspace"  # any host containing this stays in-frame
TABLE_STYLE = "border-collapse:collapse;width:100%;"
CELL_STYLE = "border:1px solid #999;padding:4px 8px;text-align:left;vertical-align:top;"

_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
_OPEN_A = re.compile(r"<a\s[^>]*>", re.IGNORECASE)
_HREF = re.compile(r'href=["\']([^"\']+)["\']', re.IGNORECASE)


def external_links_new_tab(html: str) -> str:
    """Add target="_blank" rel="noopener" to links that leave Brightspace."""

    def fix(match: re.Match) -> str:
        tag = match.group(0)
        href = _HREF.search(tag)
        if href is None or "target=" in tag.lower():
            return tag
        url = href.group(1)
        if not url.lower().startswith(("http://", "https://")):
            return tag
        if BRIGHTSPACE_HOST in urlparse(url).netloc.lower():
            return tag
        return f'{tag[:-1].rstrip()} target="_blank" rel="noopener">'

    return _OPEN_A.sub(fix, html)


def style_tables(html: str) -> str:
    """Write table borders inline and give header cells scope="col"."""
    html = html.replace("<table>", f'<table style="{TABLE_STYLE}">')
    html = html.replace("<th>", f'<th scope="col" style="{CELL_STYLE}">')
    return html.replace("<td>", f'<td style="{CELL_STYLE}">')


def convert(md_text: str) -> str:
    """Return the Brightspace-ready HTML fragment for a markdown page."""
    md_text = _COMMENT.sub("", md_text)
    html = markdown.markdown(md_text, extensions=["extra", "sane_lists"])
    return style_tables(external_links_new_tab(html))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("markdown_file", type=Path)
    args = parser.parse_args()
    out = args.markdown_file.with_suffix(".html")
    out.write_text(
        convert(args.markdown_file.read_text(encoding="utf-8")), encoding="utf-8"
    )
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
