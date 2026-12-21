# Chi Fox Substack feed

Short Substack versions of articles from [chifox.co.uk](https://www.chifox.co.uk/), published as an RSS feed for Substack's post importer.

- `posts/` holds one file per post: a few header lines, `---`, then the HTML body.
- `python3 build.py` rebuilds `docs/feed.xml` (the feed) and `docs/index.html` (the preview).
