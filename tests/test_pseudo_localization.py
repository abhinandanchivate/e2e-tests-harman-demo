import pytest
from fixtures.i18n_fixture import get_locale_config
from utils.i18n_helpers import verify_pseudo_locale

class TestPseudoLocalization:
    '''Section 14: Pseudo-Localization Testing'''
    
    @pytest.mark.pseudo
    def test_pseudo_locale_verification(self, browser, base_url):
        context = browser.new_context(locale='en-XA')
        page = context.new_page()
        page.goto(f"{base_url}?lang=en-XA")
        page.wait_for_load_state("networkidle")
        
        title = page.locator('[data-testid="product-title"]').text_content()
        result = verify_pseudo_locale(title)
        assert result['is_valid'], f"Invalid pseudo: {title}"
        assert result['has_prefix']
        assert result['has_suffix']
        assert result['has_accents']
        context.close()
    
    @pytest.mark.pseudo
    def test_string_expansion_layout(self, browser, base_url):
        ctx_en = browser.new_context(locale='en-US')
        page_en = ctx_en.new_page()
        page_en.goto(f"{base_url}?lang=en-US")
        page_en.wait_for_load_state("networkidle")
        
        ctx_ps = browser.new_context(locale='en-XA')
        page_ps = ctx_ps.new_page()
        page_ps.goto(f"{base_url}?lang=en-XA")
        page_ps.wait_for_load_state("networkidle")
        
        btn_en = page_en.locator('[data-testid="add-to-cart-button"]').bounding_box()
        btn_ps = page_ps.locator('[data-testid="add-to-cart-button"]').bounding_box()
        
        assert btn_ps['width'] >= btn_en['width']
        ctx_en.close()
        ctx_ps.close()
