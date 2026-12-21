# Attribution, Prior Art, and Originality Notice

This repository contains **original, clean-room Python standard library code and curated catalog metadata** released under the MIT License ([LICENSE](LICENSE)). No third-party scraping engines or proprietary SDKs are copied or vendored into this repository; each catalogued project or service remains governed by its own upstream license and terms of use.

| Concept / Standard Used | Foundational Author(s) / Body | Reference | Our Implementation |
| --- | --- | --- | --- |
| Robots Exclusion Protocol | M. Koster, G. Illyes, H. Zeller, L. Sassman | IETF RFC 9309 (`robots.txt` standard) | Responsible crawling guidance and taxonomy separating managed APIs, crawlers, browser engines, and readers in `report.py` and `data.py`. |
| Browser Automation Protocols | W3C Browser Testing and Tools WG | W3C WebDriver & WebDriver BiDi Specifications | `browser_based` automation engine classification in `data.py`. |
| Software License Identification & CSV Export | Linux Foundation / SPDX Workgroup; Y. Shafranovich | SPDX License List; IETF RFC 4180 (CSV Format) | Verified license metadata and deterministic JSON/CSV export in `data.py` and `main.py`. |

Please report any license metadata correction or attribution request via the repository issue tracker.
