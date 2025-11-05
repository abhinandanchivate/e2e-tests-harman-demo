import pytest

class TestPluralization:
    '''Section 18: Pluralization & Gender Rules Testing'''
    
    @pytest.mark.pluralization
    def test_plural_forms(self, page, base_url):
        page.goto(f"{base_url}/product?lang=en-US")
        page.wait_for_load_state("networkidle")
        
        stock = page.locator('[data-testid="stock-status"]').text_content()
        assert '15 items' in stock.lower() or '15' in stock
    
    @pytest.mark.pluralization
    def test_gender_content(self, page, base_url):
        page.goto(f"{base_url}/product?lang=en-US")
        page.wait_for_load_state("networkidle")
        gender = page.locator('[data-testid="gender-tag"]')
        assert gender.is_visible()
        assert 'everyone' in gender.text_content().lower()
    
    @pytest.mark.pluralization
    def test_checkout_item_count(self, page, base_url):
        page.goto(f"{base_url}/checkout?lang=en-US")
        page.wait_for_load_state("networkidle")
        items = page.locator('[data-testid="item-count"]').text_content()
        assert '3 items' in items.lower() or '3' in items
