"""Rendered behavior: Playwright against a local static server."""


def load(page, site_server, wait=400):
    errors, failed = [], []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("requestfailed", lambda r: failed.append(r.url))
    page.goto(site_server, wait_until="networkidle")
    page.wait_for_timeout(wait)
    return errors, failed


def test_page_loads_clean(page, site_server):
    errors, failed = load(page, site_server)
    assert not errors, f"console errors: {errors}"
    assert not failed, f"failed requests: {failed}"
    assert page.title() == "NGP"


def test_hero_headline_prominent(page, site_server):
    load(page, site_server)
    h1 = page.locator(".hero_banner h1")
    style = h1.evaluate("e => { const s = getComputedStyle(e); return [s.color, s.fontWeight, s.fontSize]; }")
    assert style[0] == "rgb(255, 255, 255)", "headline must be white"
    assert style[1] == "700", "headline must be bold"
    assert style[2] == "40px"
    b = page.locator(".hero_banner h1 b")
    assert b.evaluate("e => getComputedStyle(e).fontSize") == "46px"


def test_hero_background_is_webp_imageset(page, site_server):
    load(page, site_server)
    bg = page.locator(".hero_banner").evaluate("e => getComputedStyle(e).backgroundImage")
    assert "image-set" in bg and "webp" in bg


def test_system_font_stack(page, site_server):
    load(page, site_server)
    ff = page.locator(".hero_banner h1").evaluate("e => getComputedStyle(e).fontFamily")
    assert "Segoe UI" in ff


def test_carousel_loops(page, site_server):
    load(page, site_server)
    page.locator(".block-3-section-new").scroll_into_view_if_needed()
    page.wait_for_timeout(300)

    def active():
        return page.evaluate(
            "document.querySelector('.block-3-section-new .swiper-slide-active"
            " .block3Slider__position').innerText"
        )

    first = active()
    for _ in range(3):
        page.click(".block-3-section-new .swiper-button-next")
        page.wait_for_timeout(400)
    assert active() == first, "3 next-clicks over 3 slides must wrap to the first"


def test_back_to_top(page, site_server):
    load(page, site_server)
    btn = page.locator(".back_to_top")
    assert not btn.is_visible(), "hidden at top of page"
    page.evaluate("window.scrollTo(0, 4000)")
    page.wait_for_timeout(500)
    assert btn.is_visible(), "visible after scrolling"
    btn.click()
    page.wait_for_timeout(1500)
    assert page.evaluate("window.scrollY") == 0


def test_anchor_navigation(page, site_server):
    load(page, site_server)
    page.click('header a[href="#sectors"]')
    page.wait_for_timeout(1500)  # theme uses smooth scrolling
    y = page.locator("#sectors").evaluate("e => e.getBoundingClientRect().y")
    assert abs(y) < 120, f"#sectors should land near viewport top, got {y}"


def test_partner_links_rendered(page, site_server):
    load(page, site_server)
    checks = {
        "header .logo_emblem_link": "https://gov.uz/en",
        ".info_gov": "https://gov.uz/en",
        "a.dev_by_row": "https://gov.uz/en",
        ".info_wb": "https://www.worldbank.org/en/country/uzbekistan",
        ".footer_wb_link": "https://www.worldbank.org/en/country/uzbekistan",
    }
    for sel, expected in checks.items():
        href = page.locator(sel).first.get_attribute("href")
        assert href == expected, f"{sel}: {href}"


def test_badge_geometry(page, site_server):
    load(page, site_server)
    emblem_c = page.evaluate(
        "(() => { const r = document.querySelector('.info_gov img').getBoundingClientRect();"
        " return r.x + r.width / 2; })()"
    )
    globe_c = page.evaluate(
        "(() => { const r = document.querySelector('.info_wb svg').getBoundingClientRect();"
        " return r.x + r.width / 2; })()"
    )
    assert abs(emblem_c - globe_c) < 3, "WB globe centered on the emblem axis"
    gov_x = page.evaluate("document.querySelector('.info_gov p').getBoundingClientRect().x")
    wb_x = page.evaluate("document.querySelector('.info_wb p').getBoundingClientRect().x")
    assert abs(gov_x - wb_x) < 3, "partner labels left-aligned"


def test_mobile_logo_clears_hamburger(mobile_page, site_server):
    load(mobile_page, site_server)
    logo_r = mobile_page.evaluate("document.querySelector('header .logo').getBoundingClientRect().right")
    ham_x = mobile_page.evaluate("document.querySelector('header .menu_opener').getBoundingClientRect().x")
    assert ham_x - logo_r > 5, f"logo overlaps hamburger (clearance {ham_x - logo_r:.1f}px)"
