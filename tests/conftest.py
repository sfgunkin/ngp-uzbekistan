import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PORT = 8798
LOCAL_URL = f"http://localhost:{PORT}/index.html"
LIVE_URL = "https://sfgunkin.github.io/ngp-uzbekistan/"


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "live: tests against the deployed GitHub Pages site (set RUN_LIVE=1)"
    )


def pytest_collection_modifyitems(config, items):
    if os.environ.get("RUN_LIVE") == "1":
        return
    skip = pytest.mark.skip(reason="live tests skipped (set RUN_LIVE=1 to run)")
    for item in items:
        if "live" in item.keywords:
            item.add_marker(skip)


@pytest.fixture(scope="session")
def html():
    return (ROOT / "index.html").read_text(encoding="utf-8")


@pytest.fixture(scope="session")
def overrides_css():
    return (ROOT / "assets/css/template-overrides.css").read_text(encoding="utf-8")


@pytest.fixture(scope="session")
def main_css():
    return (ROOT / "assets/css/main.css").read_text(encoding="utf-8")


@pytest.fixture(scope="session")
def site_server():
    proc = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(PORT)],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for _ in range(30):
        try:
            urllib.request.urlopen(f"http://localhost:{PORT}/", timeout=1)
            break
        except Exception:
            time.sleep(0.5)
    else:
        proc.terminate()
        raise RuntimeError("local server did not start")
    yield LOCAL_URL
    proc.terminate()
    proc.wait(timeout=10)


@pytest.fixture(scope="session")
def browser():
    from playwright.sync_api import sync_playwright

    pw = sync_playwright().start()
    browser = pw.chromium.launch()
    yield browser
    browser.close()
    pw.stop()


@pytest.fixture()
def page(browser):
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()
    yield page
    ctx.close()


@pytest.fixture()
def mobile_page(browser):
    ctx = browser.new_context(viewport={"width": 390, "height": 844})
    page = ctx.new_page()
    yield page
    ctx.close()


def local_asset_refs(html):
    """All local asset paths referenced from index.html (query strings stripped)."""
    refs = set(re.findall(r'(?:src|href)="(assets/[^"?#]+)', html))
    return sorted(refs)
