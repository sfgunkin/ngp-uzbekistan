"""Smoke tests against the deployed GitHub Pages site (opt-in: RUN_LIVE=1)."""
import urllib.error
import urllib.request

import pytest

from conftest import LIVE_URL

pytestmark = pytest.mark.live


def status(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "ngp-tests"})
    try:
        return urllib.request.urlopen(req, timeout=20).status
    except urllib.error.HTTPError as e:
        return e.code


def test_site_is_up():
    assert status(LIVE_URL) == 200


def test_key_assets_served():
    for path in (
        "assets/css/main.css",
        "assets/css/template-overrides.css",
        "assets/js/site.js",
        "assets/img/tashkent-hero.webp",
        "assets/img/emblem.png",
        "assets/img/og-image.jpg",
    ):
        assert status(LIVE_URL + path) == 200, path


def test_removed_pdfs_are_gone():
    assert status(LIVE_URL + "assets/documents/ngp-background-paper.pdf") == 404
