"""Write the redirect-only site that replaces the docs on GitHub Pages.

The docs now live at https://dash-upset.phylatech.com. GitHub Pages cannot send
server redirects, so every old address gets a small HTML page that forwards the
visitor (and search engines, through rel=canonical and a meta refresh) to the
same page on the new site, keeping any query string and #anchor.

Usage: python scripts/build_pages_redirects.py OUTPUT_DIR
"""

from __future__ import annotations

import sys
from html import escape
from pathlib import Path

NEW_ORIGIN = "https://dash-upset.phylatech.com"
# GitHub Pages serves this project under /dash-upset/; old PR previews lived
# under /dash-upset/pr-preview/pr-<n>/. Both map onto the new site's root.
SCRIPT = (
    """<script>
(function () {
  var path = location.pathname.replace(/^\\/dash-upset/, "");
  path = path.replace(/^\\/pr-preview\\/pr-\\d+/, "");
  path = path.replace(/\\.html$/, "").replace(/\\/index$/, "/");
  if (path === "") path = "/";
  location.replace(\""""
    + NEW_ORIGIN
    + """" + path + location.search + location.hash);
})();
</script>"""
)

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>dash-upset docs have moved</title>
<link rel="canonical" href="{url}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={url}">
{script}
</head>
<body>
<p>The dash-upset docs have moved to <a href="{url}">{url}</a>.</p>
</body>
</html>
"""

# Old page -> its address on the new site (Cloudflare serves clean URLs).
PAGES = {
    "index.html": "/",
    "explorer.html": "/explorer",
    "reference.html": "/reference",
    # Any other old address, including old PR previews, lands here.
    "404.html": "/",
}


def main(out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, path in PAGES.items():
        url = escape(NEW_ORIGIN + path, quote=True)
        (out / name).write_text(TEMPLATE.format(url=url, script=SCRIPT))
    (out / ".nojekyll").write_text("")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
