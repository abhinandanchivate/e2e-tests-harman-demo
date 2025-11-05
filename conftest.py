import pytest
from playwright.sync_api import Page
from fixtures.i18n_fixture import LocaleConfig, get_locale_config

@pytest.fixture(scope="session")
def base_url():
    return "http://localhost:5173"

@pytest.fixture
def locale_config(request) -> LocaleConfig:
    marker = request.node.get_closest_marker("locale_config")
    locale_code = marker.args[0] if marker else "en-US"
    return get_locale_config(locale_code)

@pytest.fixture
def i18n_page(page: Page, locale_config: LocaleConfig, base_url: str):
    page.add_init_script(f"localStorage.setItem('preferredLocale', '{locale_config.code}');")
    page.goto(base_url)
    page.wait_for_load_state("networkidle")
    yield page
