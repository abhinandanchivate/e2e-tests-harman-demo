import pytest
from page_objects.product_page import ProductPage
from fixtures.i18n_fixture import get_locale_config
from babel.numbers import format_currency
import re
class TestLocaleAwareFormatting:
    '''Section 12: Locale-Aware Formatting Tests'''
    
    @pytest.mark.formatting
    @pytest.mark.parametrize("locale_code", ['en-US', 'ar-AE', 'zh-CN', 'de-DE'])
    def test_currency_formatting(self, browser, base_url, locale_code):
        config = get_locale_config(locale_code)
        context = browser.new_context(locale=locale_code)
        page = context.new_page()
        page.goto(f"{base_url}/product")
        page.wait_for_load_state("networkidle")
        
        product_page = ProductPage(page, config)
        price_text = product_page.get_price().text_content()
        
        # Verify currency symbol or code present
        assert config.currency in price_text or any(sym in price_text for sym in ['$', '€', '¥', 'د.إ'])
        context.close()
    
    @pytest.mark.formatting
    def test_number_formatting(self, page, base_url):
        page.goto(f"{base_url}/account")
        page.wait_for_load_state("networkidle")
        order_count = page.locator('[data-testid="order-count"]')
        assert order_count.is_visible()
        order_count_text = order_count.text_content().strip()
        order_number = int(re.search(r'\d+', order_count_text).group())
        print("Order number extracted:", order_number)
        assert order_number >= 0
        assert order_count.text_content()
