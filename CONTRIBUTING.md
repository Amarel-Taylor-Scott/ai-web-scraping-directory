# Contributing

This is a curated directory of public **web-scraping & crawling tools**. Listings
are pointers to upstream repos/homepages (name, org, category, license) — no
third-party code is vendored.

## Add or update an entry

1. Edit [`data.py`](data.py) — add a `Tool(...)` with the correct category, the
   `open_source` flag, the EXACT license (or `"Proprietary"`), a short note, and
   the canonical link (GitHub repo for OSS, homepage for hosted services). Omit
   anything you can't verify.
2. Run `python main.py generate` to refresh `README.md`.
3. Run `pytest -q`.
4. Open a PR linking the project.

## Quality bar

- Record the EXACT license for OSS tools; mark hosted-only services `Proprietary`.
- Categorize accurately (managed API vs framework vs browser engine vs reader).
- Be a good web citizen: tools listed here should be used in line with each
  site's terms, `robots.txt`, and applicable law.
- `python main.py generate` must leave `README.md` unchanged in CI.
