"""AI Web Scraping & Crawling Directory: curated registry.

A catalog of tools for getting web data into AI/LLM pipelines: managed scraping
APIs, open-source crawling frameworks, browser-automation engines, and
"reader" extractors that turn a URL into clean text/markdown.

Each entry records: name, org, category, whether it is open source, its license
(or "Proprietary"), a short note, and a canonical link (GitHub repo for OSS,
homepage for hosted services). Curation is best-effort and PR-correctable;
licenses/entries that couldn't be verified are omitted rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    managed_api = "managed_api"
    framework = "framework"
    browser_based = "browser_based"
    reader = "reader"

    @property
    def label(self) -> str:
        return {
            "managed_api": "Managed Scraping & Data APIs",
            "framework": "Open-Source Frameworks & Crawlers",
            "browser_based": "Browser Automation Engines",
            "reader": "Readers & Content Extractors (URL → clean text/markdown)",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo for OSS, homepage for hosted services
    open_source: bool
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry: curated, public web-scraping / crawling tools (links only).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Managed scraping & data APIs ---
    Tool("Firecrawl", "Firecrawl (Mendable)", Category.managed_api,
         "https://github.com/mendableai/firecrawl", True, "AGPL-3.0",
         note="Crawl + scrape sites into LLM-ready markdown; hosted API and open core.",
         tags=("llm", "markdown", "popular")),
    Tool("Apify", "Apify", Category.managed_api, "https://apify.com", False, "Proprietary",
         note="Actor platform + marketplace of hosted scrapers and the Crawlee SDK.",
         tags=("platform", "actors")),
    Tool("Bright Data", "Bright Data", Category.managed_api, "https://brightdata.com", False, "Proprietary",
         note="Proxies + Web Scraper / Unlocker APIs at scale.",
         tags=("proxies", "scale")),
    Tool("Zyte", "Zyte", Category.managed_api, "https://www.zyte.com", False, "Proprietary",
         note="Zyte API for automatic extraction and ban handling (ex-Scrapinghub).",
         tags=("extraction", "anti-ban")),
    Tool("ScraperAPI", "ScraperAPI", Category.managed_api, "https://www.scraperapi.com", False, "Proprietary",
         note="Proxy + rendering API that returns page HTML.",
         tags=("proxy", "rendering")),
    Tool("ScrapingBee", "ScrapingBee", Category.managed_api, "https://www.scrapingbee.com", False, "Proprietary",
         note="Rendering + proxy API for scraping JS-heavy sites.",
         tags=("rendering", "proxy")),
    Tool("Oxylabs", "Oxylabs", Category.managed_api, "https://oxylabs.io", False, "Proprietary",
         note="Proxies and dedicated Scraper APIs (SERP, e-commerce, web).",
         tags=("proxies", "serp")),
    Tool("Browserbase", "Browserbase", Category.managed_api, "https://www.browserbase.com", False, "Proprietary",
         note="Hosted headless browsers for automation/scraping at scale.",
         tags=("headless", "infra")),
    Tool("Diffbot", "Diffbot", Category.managed_api, "https://www.diffbot.com", False, "Proprietary",
         note="Automatic extraction APIs + a web knowledge graph.",
         tags=("knowledge-graph", "extraction")),
    Tool("Tavily", "Tavily", Category.managed_api, "https://tavily.com", False, "Proprietary",
         note="Search + extract API built for LLM agents and RAG.",
         tags=("search", "agents", "rag")),
    Tool("Exa", "Exa", Category.managed_api, "https://exa.ai", False, "Proprietary",
         note="Neural/keyword search API with content retrieval for AI.",
         tags=("search", "neural")),
    Tool("SerpApi", "SerpApi", Category.managed_api, "https://serpapi.com", False, "Proprietary",
         note="Structured search-engine results (Google/Bing/etc.) API.",
         tags=("serp", "search")),

    # --- Open-source frameworks & crawlers ---
    Tool("Scrapy", "Scrapy project", Category.framework,
         "https://github.com/scrapy/scrapy", True, "BSD-3-Clause",
         note="Mature, fast Python crawling/scraping framework.",
         tags=("python", "classic", "popular")),
    Tool("Crawl4AI", "unclecode", Category.framework,
         "https://github.com/unclecode/crawl4ai", True, "Apache-2.0",
         note="LLM-friendly crawler producing clean markdown for RAG.",
         tags=("python", "llm", "markdown")),
    Tool("ScrapeGraphAI", "ScrapeGraphAI", Category.framework,
         "https://github.com/ScrapeGraphAI/Scrapegraph-ai", True, "MIT",
         note="LLM + graph pipelines that scrape by natural-language prompt.",
         tags=("python", "llm")),
    Tool("Colly", "gocolly", Category.framework,
         "https://github.com/gocolly/colly", True, "Apache-2.0",
         note="Fast and elegant scraping framework for Go.",
         tags=("go", "fast")),
    Tool("Katana", "ProjectDiscovery", Category.framework,
         "https://github.com/projectdiscovery/katana", True, "MIT",
         note="Fast crawler in Go (headless + standard) for recon/mapping.",
         tags=("go", "crawler", "recon")),
    Tool("Beautiful Soup", "Leonard Richardson", Category.framework,
         "https://www.crummy.com/software/BeautifulSoup/", True, "MIT",
         note="Forgiving Python HTML/XML parser for pulling data out of pages.",
         tags=("python", "parser", "classic")),

    # --- Browser automation engines ---
    Tool("Playwright", "Microsoft", Category.browser_based,
         "https://github.com/microsoft/playwright", True, "Apache-2.0",
         note="Cross-browser automation (Chromium/Firefox/WebKit), multi-language.",
         tags=("browser", "cross-browser", "popular")),
    Tool("Puppeteer", "Google", Category.browser_based,
         "https://github.com/puppeteer/puppeteer", True, "Apache-2.0",
         note="High-level Chrome/Chromium control via DevTools (Node).",
         tags=("browser", "chrome", "node")),
    Tool("Selenium", "Selenium", Category.browser_based,
         "https://github.com/SeleniumHQ/selenium", True, "Apache-2.0",
         note="The long-standing WebDriver browser-automation suite.",
         tags=("browser", "webdriver", "classic")),
    Tool("Splash", "Zyte", Category.browser_based,
         "https://github.com/scrapinghub/splash", True, "GPL-3.0",
         note="Scriptable headless browser with an HTTP API for JS rendering.",
         tags=("rendering", "headless")),
    Tool("browser-autopilot", "Amarel-Taylor-Scott", Category.browser_based,
         "https://github.com/Amarel-Taylor-Scott/browser-autopilot", True, "MIT",
         note="Declarative LLM browser-automation engine with self-troubleshooting recovery and session recording.",
         tags=("browser", "declarative", "automation", "recording")),

    # --- Readers & content extractors ---
    Tool("Jina Reader", "Jina AI", Category.reader,
         "https://github.com/jina-ai/reader", True, "Apache-2.0",
         note="r.jina.ai: prepend a URL to get clean, LLM-ready content.",
         tags=("llm", "markdown", "url")),
    Tool("Readability", "Mozilla", Category.reader,
         "https://github.com/mozilla/readability", True, "Apache-2.0",
         note="Standalone version of Firefox Reader View's article extractor.",
         tags=("article", "extraction")),
    Tool("MarkItDown", "Microsoft", Category.reader,
         "https://github.com/microsoft/markitdown", True, "MIT",
         note="Convert HTML/Office/PDF and more into Markdown for LLMs.",
         tags=("markdown", "convert")),
    Tool("html2text", "Alir3z4", Category.reader,
         "https://github.com/Alir3z4/html2text", True, "GPL-3.0",
         note="Convert HTML into clean, readable Markdown/plain text.",
         tags=("markdown", "convert")),
    Tool("docdense", "Amarel-Taylor-Scott", Category.reader,
         "https://github.com/Amarel-Taylor-Scott/docdense", True, "MIT",
         note="Pure-stdlib deterministic documentation extractor stripping HTML boilerplate into dense, token-chunked text for RAG.",
         tags=("markdown", "html", "chunking", "stdlib")),
]
