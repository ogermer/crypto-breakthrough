#!/usr/bin/env python3
"""Inline the Latin subsets of the two typefaces into index.html and links.html as base64,
so the page works offline. Run from the repo root: python3 tools/embed-fonts.py"""
import base64, re, urllib.request, pathlib
CSS = ("https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1"
       "&family=Schibsted+Grotesk:wght@400..700&display=swap")
UA = {"User-Agent": "Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/124 Safari/537.36"}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()
css = get(CSS).decode()
out = []
for m in re.finditer(r"/\* latin \*/\s*(@font-face\s*{[^}]*})", css):
    block = m.group(1)
    url = re.search(r"url\((https://[^)]+)\)", block).group(1)
    data = base64.b64encode(get(url)).decode()
    out.append(block.replace(url, "data:font/woff2;base64," + data))
for name in ("index.html", "de.html", "links.html", "rework-mockup.html", "impressum.html", "datenschutz.html"):
    p = pathlib.Path(name)
    html = p.read_text()
    html = re.sub(r"/\*FONTS:START\*/.*?/\*FONTS:END\*/",
                  lambda _: "/*FONTS:START*/\n" + "\n".join(out) + "\n/*FONTS:END*/", html, flags=re.S)
    p.write_text(html)
    print(name, ":", len(out), "faces embedded;", round(len(html) / 1024), "KB")
