---
name: ai-web-scraping-directory
description: Pure-stdlib curated directory and CLI for AI web scraping and crawling tools across managed data APIs, open-source crawlers, browser automation engines, and URL-to-Markdown content extractors.
---

# ai-web-scraping-directory

Use this skill to list, filter (by category or open-source license), search, export, and regenerate the curated directory of web scraping, crawling, browser-automation, and URL-to-Markdown extraction tools (`scrape-dir` / `python3 main.py`).

## Guarantees and Scope

- Pure Python 3.10+ standard library runtime (`argparse`, `csv`, `dataclasses`, `enum`, `json`, `pathlib`): zero third-party runtime dependencies and zero network calls.
- Schema-validated catalog (`data.py`): every `Tool` record specifies `name`, `org`, `category` (`managed_api`, `framework`, `browser_based`, `reader`), `url`, `open_source`, verified `license`, `note`, and `tags`.
- Deterministic `README.md` generation (`report.py` via `python3 main.py generate`) verified in CI via `git diff --exit-code README.md`. Always respect target site terms, `robots.txt` (RFC 9309), and applicable law when running external crawlers.

## Deterministic CLI Workflow

```bash
# 1. List all scraping & extraction tools or filter open-source / category subsets
python3 main.py list
python3 main.py list --open-source
python3 main.py list --category reader
python3 main.py list --category browser_based

# 2. Search across tool names, organizations, formats, and tags
python3 main.py search markdown
python3 main.py search stdlib
python3 main.py stats

# 3. Export machine-readable JSON or CSV
python3 main.py export --format json
python3 main.py export --format csv > /tmp/ai_web_scrapers.csv

# 4. Regenerate README.md after updating data.py or report.py and run tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Calibration

When ingesting extracted web pages (`docdense`, `Crawl4AI`, `Jina Reader`, `MarkItDown`) into an **Analog `0-100` Org Brain** (`org-brain-generator`), attach provenance timestamps and evaluate extracted claims across continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, Freshness, Authority, and Contention scales calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), keeping sub-`70%` uncorroborated web snippets retained in the analog manifold with their exact `0-100` score.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Attribution and prior-art notice: [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)
- License terms: [LICENSE](LICENSE)
