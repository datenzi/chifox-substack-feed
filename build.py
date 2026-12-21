"""Build docs/feed.xml (for Substack's importer) and docs/index.html (preview) from posts/."""
import html
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://www.chifox.co.uk/"
TRACK = "?utm_source=substack&utm_medium=referral"


def load(path):
    head, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
    post = dict(line.split(": ", 1) for line in head.splitlines())
    body = body.replace("{link}", html.escape(post["source"] + TRACK))
    img = html.escape(post["image"])
    post["body"] = f'<figure><img src="{img}" alt=""></figure>\n{body}'
    post["guid"] = "chifox-substack-" + path.stem
    return post


posts = sorted((load(p) for p in (ROOT / "posts").glob("*.html")),
               key=lambda p: parsedate_to_datetime(p["date"]), reverse=True)
e = html.escape
items = "".join(f"""
<item>
<title>{e(p['title'])}</title>
<link>{e(p['source'])}</link>
<guid isPermaLink="false">{p['guid']}</guid>
<pubDate>{p['date']}</pubDate>
<dc:creator>Chi Fox</dc:creator>
<description>{e(p['summary'])}</description>
<content:encoded><![CDATA[{p['body']}]]></content:encoded>
</item>""" for p in posts)
out = ROOT / "docs"
out.mkdir(exist_ok=True)
(out / "feed.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/">
<channel>
<title>Chi Fox</title>
<link>{SITE}</link>
<description>Practical notes on data, AI and digital</description>
<language>en-GB</language>{items}
</channel>
</rss>
""", encoding="utf-8")
articles = "<hr>".join(f"<article><h1>{e(p['title'])}</h1><p class=s>{e(p['summary'])}</p>{p['body']}</article>" for p in posts)
(out / "index.html").write_text(f"""<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Substack preview</title><style>body{{max-width:680px;margin:40px auto;padding:0 20px;font:19px/1.6 Georgia,serif;color:#222;background:#fff}}
h1,h2{{line-height:1.2;font-family:system-ui,sans-serif}}.s{{color:#666}}img{{max-width:100%}}figure{{margin:0}}
blockquote{{border-left:3px solid #c50;margin-left:0;padding-left:20px}}a{{color:#b40}}</style></head><body>{articles}</body></html>
""", encoding="utf-8")
print(len(posts), "post(s) built")
