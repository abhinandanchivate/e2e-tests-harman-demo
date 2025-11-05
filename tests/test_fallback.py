import pytest
from page_objects.base_page import BasePage

class TestLanguageFallback:
    '''Section 17: Language Fallback & Coverage Tests'''
    
    @pytest.mark.fallback
    def test_fallback_chain(self, page, base_url):
        page.goto(f"{base_url}?lang=xx-XX")
        page.wait_for_load_state("networkidle")
        assert page.locator('[data-testid="product-title"]').is_visible()
    
    @pytest.mark.fallback
    def test_missing_translation_handling(self, page, base_url):
        page.goto(f"{base_url}?lang=en-US")
        page.wait_for_load_state("networkidle")
        content = page.content()
        assert 'product.title' not in content
        assert 'nav.home' not in content
    
    @pytest.mark.fallback
    def test_language_availability(self, page, base_url):
        page.goto(base_url)
        page.wait_for_load_state("networkidle")
        page.click('[data-testid="locale-switcher"]')
        options = page.locator('[data-testid^="locale-option-"]').all()
        assert len(options) >= 5
