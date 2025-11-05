import pytest
import re

class TestUnicodeSupport:
    '''Section 15: Unicode & Character Support Testing'''
    
    @pytest.mark.unicode
    @pytest.mark.parametrize("locale_code,pattern", [
        ('ar-AE', r'[\u0600-\u06FF]'),
        ('zh-CN', r'[\u4E00-\u9FFF]'),
        ('en-XA', r'[\u0590-\u05FF]'),
    ])
    def test_complex_scripts(self, browser, base_url, locale_code, pattern):
        context = browser.new_context(locale=locale_code)
        page = context.new_page()
        page.goto(f"{base_url}/product?lang={locale_code}")
        page.wait_for_load_state("networkidle")
        
        title = page.locator('[data-testid="product-title"]').text_content()
        assert re.search(pattern, title), f"No {locale_code} chars in: {title}"
        context.close()
    
    @pytest.mark.unicode
    def test_unicode_name_display(self, page, base_url):
        page.goto(f"{base_url}/account?lang=ar-AE")
        page.wait_for_load_state("networkidle")
        welcome = page.locator('[data-testid="welcome-message"]').text_content()
        assert 'محمد' in welcome
