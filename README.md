# New Growth Program — Uzbekistan

Static single-page site for the New Growth Program (NGP) for Uzbekistan,
based on the NGP background paper (Benhassine & Lokshin, 2026). The layout
replicates economyoffuture.gov.ua (WordPress "sitegist" theme), rebuilt as
a self-contained static page with Uzbekistan content.

## Structure

```
index.html                  the whole site (single page)
assets/css/main.css         vendored theme stylesheet (modified: e-Ukraine
                            webfonts replaced with a system font stack)
assets/css/template-overrides.css   all local styling on top of the theme
assets/js/jquery-3.7.1.min.js, swiper.js   vendored libraries
assets/js/main.js           vendored theme script (one change: loop:true)
assets/js/site.js           site-specific behavior (back-to-top)
assets/img/                 emblem, hero, portraits, favicons, OG image
```

The Resources section lists the NGP documents by title only. The PDFs are
deliberately NOT in this public repo (drafts, not for circulation); local
copies live in `..\Site_PDFs\`, regenerable from the source DOCX/PPTX files
in the parent folder via Word/PowerPoint export.

```
```

## Run locally

```
python -m http.server 8791
# open http://localhost:8791/index.html
```

## Tests

```
python -m pytest tests/ -q            # static + rendered checks (needs playwright + chromium)
RUN_LIVE=1 python -m pytest tests/ -q # also smoke-tests the deployed site
```

Three layers: `test_static.py` parses the HTML/CSS (asset integrity, meta
tags, accessibility attributes, content invariants); `test_rendered.py`
drives headless Chromium against a local server (console errors, headline
styling, carousel loop, back-to-top, anchor scrolling, badge geometry,
mobile header clearance); `test_live.py` checks the deployed site is up
and the removed PDFs stay gone.

## Deploy

Any static host (nginx, GitHub Pages, Netlify, S3+CloudFront): serve the
repository root as the docroot. Before going public:

1. **`<meta name="robots" content="noindex">`** is set because the underlying
   paper is a *not-for-circulation* draft — remove it only when the content
   is cleared for publication.
2. Set an **absolute URL** in the `og:image` meta tag (scrapers do not
   resolve relative OG paths).
3. Cache-busting is manual: bump the `?v=` query on CSS/JS links when
   editing those files.

## Content and asset provenance

- Quotes: Mirziyoyev (president.uz, TIIF 2024), Kuchkarov (The Investor
  Uzbekistan 2023), Benhassine (World Bank CPSD press release, July 2026).
- Photos: Mirziyoyev — Wikimedia Commons CC BY-SA 4.0; Kuchkarov —
  World Bank Live experts page; Benhassine — World Bank staff photo.
  A visible credits line is advisable if the site goes public.
- State emblem extracted from uzbekistan.org; flag-stripe divider colors
  measured from the same site's logo.
- Hero photo: Tashkent aerial from a BBC StoryWorks page (licensed
  editorial content — replace with an owned/licensed image before any
  public deployment).
