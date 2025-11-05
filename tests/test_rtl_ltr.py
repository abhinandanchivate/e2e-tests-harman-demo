import pytest
from fixtures.i18n_fixture import get_rtl_locales, get_ltr_locales
from page_objects.base_page import BasePage

class TestRTLLTRLayout:
    '''Section 16: RTL/LTR Layout Testing'''
    
    # @pytest.mark.rtl
    # @pytest.mark.parametrize("locale_code", get_rtl_locales())
    # def test_rtl_direction(self, browser, base_url, locale_code):
    #     context = browser.new_context(locale=locale_code)
    #     page = context.new_page()
    #     page.goto(f"{base_url}?lang={locale_code}")
    #     page.wait_for_load_state("networkidle")
        
    #     base_page = BasePage(page)
    #     assert base_page.verify_direction('rtl')
        
    #     body_dir = page.evaluate("() => window.getComputedStyle(document.body).direction")
    #     assert body_dir == 'rtl'
    #     context.close()
    
    @pytest.mark.rtl
    @pytest.mark.parametrize("locale_code", get_rtl_locales())
    def test_rtl_direction(self, browser, base_url, locale_code):
    # Launch browser with locale context
        context = browser.new_context(locale=locale_code)
        page = context.new_page()
        page.goto(f"{base_url}?lang={locale_code}")
        page.wait_for_load_state("networkidle")

        base_page = BasePage(page)

    # Wait until <html dir="rtl"> actually appears
        # page.wait_for_function('document.documentElement.dir === "rtl"')
        page.wait_for_function(
        "() => document.readyState === 'complete' && document.documentElement.dir === 'rtl'",
        timeout=10000  # 10 seconds
)

    # Check both DOM & CSS direction
        assert base_page.verify_direction("rtl"), \
        f"Expected <html dir='rtl'> but got {base_page.get_html_direction()}"

        body_dir = page.evaluate("() => window.getComputedStyle(document.body).direction")
        assert body_dir == "rtl", f"Expected body.direction=rtl but got {body_dir}"

        context.close()

    @pytest.mark.rtl
    @pytest.mark.parametrize("locale_code", get_ltr_locales())
    def test_ltr_direction(self, browser, base_url, locale_code):
        context = browser.new_context(locale=locale_code)
        page = context.new_page()
        page.goto(f"{base_url}?lang={locale_code}")
        page.wait_for_load_state("networkidle")
        
        base_page = BasePage(page)
        assert base_page.verify_direction('ltr')
        context.close()
