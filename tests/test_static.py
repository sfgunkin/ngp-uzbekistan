"""Static checks: parse index.html and the stylesheets, no browser needed."""
import re
from html.parser import HTMLParser

from conftest import ROOT, local_asset_refs


class TagCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def collect_tags(html):
    p = TagCollector()
    p.feed(html)
    return p.tags


# ---------- assets ----------

def test_all_referenced_assets_exist(html):
    missing = [r for r in local_asset_refs(html) if not (ROOT / r).exists()]
    assert not missing, f"referenced but missing: {missing}"


def test_css_url_references_exist(overrides_css):
    refs = re.findall(r'url\("(\.\./[^"?)]+)"\)', overrides_css)
    missing = [r for r in refs if not (ROOT / "assets" / r.replace("../", "")).exists()]
    assert refs, "expected url() references in overrides css"
    assert not missing, f"CSS references missing files: {missing}"


def test_no_document_pdfs_in_repo(html):
    assert "assets/documents" not in html, "page must not reference the removed PDFs"
    assert not (ROOT / "assets/documents").exists(), "PDF folder must not exist in the repo"


# ---------- navigation ----------

def test_nav_anchors_have_targets(html):
    anchors = set(re.findall(r'href="#([a-z0-9_-]+)"', html))
    ids = set(re.findall(r'id="([a-z0-9_-]+)"', html))
    assert anchors, "expected in-page anchors"
    assert anchors <= ids, f"anchors without targets: {anchors - ids}"


def test_no_duplicate_ids(html):
    ids = re.findall(r'id="([^"]+)"', html)
    dupes = {i for i in ids if ids.count(i) > 1}
    assert not dupes, f"duplicate ids: {dupes}"


# ---------- head / meta ----------

def test_title_is_ngp(html):
    assert "<title>NGP</title>" in html


def test_required_meta_tags(html):
    for needle in (
        'name="description"',
        'name="robots" content="noindex"',
        'property="og:title"',
        'property="og:image" content="https://',
        'name="twitter:card"',
        'rel="icon"',
        'rel="apple-touch-icon"',
    ):
        assert needle in html, f"missing meta: {needle}"


# ---------- hygiene ----------

def test_no_leftover_source_site_content(html):
    assert not re.search(r"ukrain", html, re.I), "leftover source-site content"


def test_no_placeholder_text(html):
    for bad in ("Quote to be sourced", "Lorem", "TODO", "FIXME", "placeholder"):
        assert bad.lower() not in html.lower(), f"placeholder text present: {bad}"


def test_no_inline_styles_except_svg_masks(html):
    styles = re.findall(r'style="([^"]*)"', html)
    layout = [s for s in styles if "mask-type" not in s]
    assert not layout, f"inline styles found: {layout[:3]}"


def test_no_webfonts(main_css, overrides_css):
    assert "e-Ukraine" not in main_css
    assert "e-Ukraine" not in overrides_css
    assert not (ROOT / "assets/fonts").exists(), "fonts folder should be gone"
    assert "Segoe UI" in main_css


# ---------- accessibility ----------

def test_images_have_alt_and_dimensions(html):
    imgs = [a for t, a in collect_tags(html) if t == "img"]
    assert imgs, "expected images"
    problems = []
    for a in imgs:
        if not a.get("alt"):
            problems.append(f"{a.get('src')}: no alt")
        if not (a.get("width") and a.get("height")):
            problems.append(f"{a.get('src')}: missing dimensions")
    assert not problems, problems


def test_external_links_are_safe(html):
    links = [a for t, a in collect_tags(html) if t == "a" and a.get("href", "").startswith("http")]
    assert links, "expected external links"
    problems = []
    for a in links:
        if not a["href"].startswith("https://"):
            problems.append(f"{a['href']}: not https")
        if a.get("target") == "_blank" and "noopener" not in (a.get("rel") or ""):
            problems.append(f"{a['href']}: _blank without noopener")
    assert not problems, problems


def test_back_to_top_has_aria_label(html):
    m = re.search(r'<button class="back_to_top"[^>]*>', html)
    assert m and "aria-label" in m.group(0)


# ---------- content invariants ----------

def test_carousel_has_three_sourced_quotes(html):
    assert html.count('class="swiper-slide"') == 3
    for name in ("Mirziyoyev", "Kuchkarov", "Benhassine"):
        assert name in html, f"missing quote attribution: {name}"


def test_partner_links_present(html):
    assert html.count('href="https://gov.uz/en"') == 4  # header, footer, badge, dev-by
    assert html.count('href="https://www.worldbank.org/en/country/uzbekistan"') == 3  # badge, dev-by, footer


def test_section_counts(html):
    assert len(re.findall(r'class="block-4-section__item block-4-section__item-small"', html)) == 8, "goals"
    assert len(re.findall(r'class="block-6-section__item"', html)) == 3, "scenarios"
    assert len(re.findall(r'<li>\s*<svg', html)) == 8, "document rows"
    assert len(re.findall(r'<div class="number">\d</div>', html)) == 6, "sectors"


def test_key_copy(html):
    for needle in (
        "Uzbekistan@50",
        "6 candidate sectors have been identified",
        "New Growth Program",
        "$10,000 per capita income by 2041",
        "Government of Uzbekistan",
        "The World Bank",
    ):
        assert needle in html, f"missing copy: {needle}"


def test_no_domain_terminology(html):
    assert not re.search(r"\bdomains?\b", html, re.I), "renamed to sectors everywhere"
