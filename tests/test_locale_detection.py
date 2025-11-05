import pytest
from page_objects.base_page import BasePage
from fixtures.i18n_fixture import get_locale_config

class TestLocaleDetection:
    '''Section 11: Locale Detection & Switching Tests'''
    
    @pytest.mark.locale
    def test_browser_language_detection(self, browser, base_url):
        for locale in ['en-US', 'ar-AE', 'zh-CN']:
            context = browser.new_context(locale=locale)
            page = context.new_page()
            page.goto(base_url)
            page.wait_for_load_state("networkidle")
            base_page = BasePage(page)
            assert base_page.get_current_locale() == locale
            context.close()
    
    @pytest.mark.locale
    def test_url_based_locale_detection(self, page, base_url):
        for locale in ['en-US', 'ar-AE', 'zh-CN']:
            page.goto(f"{base_url}?lang={locale}")
            page.wait_for_load_state("networkidle")
            base_page = BasePage(page)
            assert base_page.get_current_locale() == locale
    
    @pytest.mark.locale
    def test_manual_locale_switching(self, page, base_url):
        base_page = BasePage(page)
        base_page.navigate_to()
        for locale in ['ar-AE', 'zh-CN', 'en-US']:
            base_page.switch_locale(locale)
            assert base_page.get_current_locale() == locale
            config = get_locale_config(locale)
            assert base_page.verify_direction(config.direction)
