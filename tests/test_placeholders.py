import pytest
from page_objects.product_page import ProductPage
from fixtures.i18n_fixture import get_locale_config

class TestPlaceholderValidation:
    '''Section 13: Placeholder & Tag Validation Tests'''
    
    @pytest.mark.placeholder
    @pytest.mark.parametrize("locale_code", ['en-US', 'ar-AE', 'zh-CN'])
    def test_parameter_injection(self, browser, base_url, locale_code):
        config = get_locale_config(locale_code)
        context = browser.new_context(locale=locale_code)
        page = context.new_page()
        page.goto(f"{base_url}/product")
        page.wait_for_load_state("networkidle")
        
        product_page = ProductPage(page, config)
        discount_text = product_page.get_discount_badge().text_content()
        
        # Should contain number, not placeholder
        assert '{{' not in discount_text
        assert '}}' not in discount_text
        assert '25' in discount_text or '٢٥' in discount_text
        context.close()
    
    @pytest.mark.placeholder
    def test_html_tag_preservation(self, page, base_url):
        page.goto(f"{base_url}/product")
        page.wait_for_load_state("networkidle")
        category = page.locator('[data-testid="category"]')
        assert category.locator('strong').count() > 0
