"""Structural and SEO regression tests for the UtilHoy root hub (utilhoy.com.es)."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

import pytest

ROOT = Path(__file__).resolve().parent.parent

SITEMAP_NS_URI = "http://www.sitemaps.org/schemas/sitemap/0.9"
SITEMAP_NS = {"sm": SITEMAP_NS_URI}

REQUIRED_FILES = [
    "index.html",
    "styles.css",
    "robots.txt",
    "sitemap.xml",
    "sitemap-index.xml",
    "aviso-legal/index.html",
    "privacidad/index.html",
    "cookies/index.html",
]

HTML_PAGES = {
    "index.html": "https://utilhoy.com.es/",
    "aviso-legal/index.html": "https://utilhoy.com.es/aviso-legal/",
    "privacidad/index.html": "https://utilhoy.com.es/privacidad/",
    "cookies/index.html": "https://utilhoy.com.es/cookies/",
}

ACTIVE_SUBDOMAINS = [
    "https://laboral.utilhoy.com.es/",
    "https://autonomos.utilhoy.com.es/",
    "https://luz.utilhoy.com.es/",
    "https://mecanografia.utilhoy.com.es/",
]

EXPECTED_ECOSYSTEM_SITEMAPS = {
    "https://utilhoy.com.es/sitemap.xml",
    "https://laboral.utilhoy.com.es/sitemap.xml",
    "https://autonomos.utilhoy.com.es/sitemap.xml",
    "https://luz.utilhoy.com.es/sitemap.xml",
    "https://mecanografia.utilhoy.com.es/sitemap.xml",
}


class PageInspector(HTMLParser):
    """Lightweight HTML5 parser using only the Python standard library."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.h1_texts: list[str] = []
        self.titles: list[str] = []
        self.meta_descriptions: list[str] = []
        self.canonicals: list[str] = []
        self.json_ld_blocks: list[str] = []
        self.links: list[str] = []

        self._in_h1 = False
        self._h1_buf: list[str] = []
        self._in_title = False
        self._title_buf: list[str] = []
        self._in_json_ld = False
        self._json_ld_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag_l = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if tag_l == "h1":
            self._in_h1 = True
            self._h1_buf = []
        elif tag_l == "title":
            self._in_title = True
            self._title_buf = []
        elif tag_l == "meta":
            if attr_map.get("name", "").strip().lower() == "description":
                self.meta_descriptions.append(attr_map.get("content", "").strip())
        elif tag_l == "link":
            rel_tokens = attr_map.get("rel", "").lower().split()
            if "canonical" in rel_tokens:
                self.canonicals.append(attr_map.get("href", "").strip())
        elif tag_l == "script":
            script_type = attr_map.get("type", "").split(";")[0].strip().lower()
            if script_type == "application/ld+json":
                self._in_json_ld = True
                self._json_ld_buf = []
        elif tag_l == "a":
            href = attr_map.get("href", "").strip()
            if href:
                self.links.append(href)

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()

        if tag_l == "h1" and self._in_h1:
            self._in_h1 = False
            self.h1_texts.append(" ".join("".join(self._h1_buf).split()))
        elif tag_l == "title" and self._in_title:
            self._in_title = False
            self.titles.append(" ".join("".join(self._title_buf).split()))
        elif tag_l == "script" and self._in_json_ld:
            self._in_json_ld = False
            self.json_ld_blocks.append("".join(self._json_ld_buf).strip())

    def handle_data(self, data: str) -> None:
        if self._in_h1:
            self._h1_buf.append(data)
        if self._in_title:
            self._title_buf.append(data)
        if self._in_json_ld:
            self._json_ld_buf.append(data)


def parse_html(rel_path: str) -> PageInspector:
    html_text = (ROOT / rel_path).read_text(encoding="utf-8")
    inspector = PageInspector()
    inspector.feed(html_text)
    inspector.close()
    return inspector


@pytest.mark.parametrize("rel_path", REQUIRED_FILES)
def test_required_files_exist_and_are_non_empty(rel_path: str) -> None:
    target = ROOT / rel_path
    assert target.is_file(), f"Missing required file: {rel_path}"
    content = target.read_text(encoding="utf-8")
    assert content.strip(), f"Required file is empty: {rel_path}"


def test_sitemap_xml_is_valid_and_only_lists_root_domain() -> None:
    xml_text = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    root = ET.fromstring(xml_text)
    assert root.tag == f"{{{SITEMAP_NS_URI}}}urlset"

    locs = [
        (el.text or "").strip()
        for el in root.findall("sm:url/sm:loc", SITEMAP_NS)
    ]
    assert locs, "sitemap.xml must list at least one URL"
    assert len(locs) == len(set(locs)), "sitemap.xml contains duplicate <loc> entries"
    assert "https://utilhoy.com.es/" in locs

    for loc in locs:
        parsed = urlparse(loc)
        assert parsed.scheme == "https", f"Non-HTTPS URL in sitemap.xml: {loc}"
        assert parsed.netloc == "utilhoy.com.es", (
            f"sitemap.xml must only list utilhoy.com.es URLs, found: {loc}"
        )


def test_sitemap_index_xml_references_exact_five_ecosystem_sitemaps() -> None:
    xml_text = (ROOT / "sitemap-index.xml").read_text(encoding="utf-8")
    root = ET.fromstring(xml_text)
    assert root.tag == f"{{{SITEMAP_NS_URI}}}sitemapindex"

    locs = [
        (el.text or "").strip()
        for el in root.findall("sm:sitemap/sm:loc", SITEMAP_NS)
    ]
    assert len(locs) == 5, f"Expected exactly 5 sitemaps, found {len(locs)}: {locs}"
    assert len(locs) == len(set(locs)), "sitemap-index.xml contains duplicate sitemaps"
    assert set(locs) == EXPECTED_ECOSYSTEM_SITEMAPS


def test_robots_txt_points_to_sitemap_index() -> None:
    robots_lines = [
        line.strip()
        for line in (ROOT / "robots.txt").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    sitemap_directives = [
        line.split(":", 1)[1].strip()
        for line in robots_lines
        if line.lower().startswith("sitemap:")
    ]
    assert sitemap_directives == ["https://utilhoy.com.es/sitemap-index.xml"], (
        f"robots.txt must declare sitemap-index.xml, found: {sitemap_directives}"
    )


@pytest.mark.parametrize("rel_path", list(HTML_PAGES))
def test_html_pages_have_single_h1(rel_path: str) -> None:
    page = parse_html(rel_path)
    assert len(page.h1_texts) == 1, f"{rel_path} has {len(page.h1_texts)} <h1> tags"
    assert page.h1_texts[0], f"{rel_path} has an empty <h1>"


@pytest.mark.parametrize("rel_path", list(HTML_PAGES))
def test_html_pages_have_single_title(rel_path: str) -> None:
    page = parse_html(rel_path)
    assert len(page.titles) == 1, f"{rel_path} has {len(page.titles)} <title> tags"
    assert page.titles[0], f"{rel_path} has an empty <title>"


@pytest.mark.parametrize("rel_path", list(HTML_PAGES))
def test_html_pages_have_single_meta_description(rel_path: str) -> None:
    page = parse_html(rel_path)
    assert len(page.meta_descriptions) == 1, (
        f"{rel_path} has {len(page.meta_descriptions)} meta description tags"
    )
    assert page.meta_descriptions[0], f"{rel_path} has an empty meta description"


@pytest.mark.parametrize("rel_path,expected_canonical", list(HTML_PAGES.items()))
def test_html_pages_have_single_https_canonical(
    rel_path: str, expected_canonical: str
) -> None:
    page = parse_html(rel_path)
    assert len(page.canonicals) == 1, (
        f"{rel_path} has {len(page.canonicals)} canonical link tags"
    )
    canonical = page.canonicals[0]
    assert canonical.startswith("https://"), f"{rel_path} canonical is not HTTPS: {canonical}"
    assert canonical == expected_canonical


@pytest.mark.parametrize("rel_path", list(HTML_PAGES))
def test_html_pages_json_ld_is_valid_when_present(rel_path: str) -> None:
    page = parse_html(rel_path)
    for idx, raw_block in enumerate(page.json_ld_blocks, start=1):
        parsed = json.loads(raw_block)
        assert isinstance(parsed, (dict, list)), (
            f"{rel_path} JSON-LD block #{idx} is not a JSON object or array"
        )


def test_index_json_ld_contains_website_and_four_active_portals() -> None:
    page = parse_html("index.html")
    assert page.json_ld_blocks, "index.html must contain at least one JSON-LD script"

    graph_nodes: list[dict] = []
    for raw_block in page.json_ld_blocks:
        data = json.loads(raw_block)
        assert data.get("@context") == "https://schema.org"
        if "@graph" in data and isinstance(data["@graph"], list):
            graph_nodes.extend(n for n in data["@graph"] if isinstance(n, dict))
        elif isinstance(data, dict):
            graph_nodes.append(data)

    websites = [n for n in graph_nodes if n.get("@type") == "WebSite"]
    assert len(websites) == 1, "index.html JSON-LD must define a WebSite node"
    assert websites[0].get("url") == "https://utilhoy.com.es/"

    item_lists = [n for n in graph_nodes if n.get("@type") == "ItemList"]
    assert len(item_lists) == 1, "index.html JSON-LD must define an ItemList node"
    listed_urls = [
        item.get("url")
        for item in item_lists[0].get("itemListElement", [])
        if isinstance(item, dict)
    ]
    assert set(listed_urls) == set(ACTIVE_SUBDOMAINS), (
        f"ItemList URLs out of sync with active portals: {listed_urls}"
    )


def test_index_links_all_four_active_subdomains() -> None:
    page = parse_html("index.html")
    linked_hrefs = set(page.links)
    missing = [url for url in ACTIVE_SUBDOMAINS if url not in linked_hrefs]
    assert not missing, f"index.html is missing links to active subdomains: {missing}"
