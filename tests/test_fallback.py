# import pytest
# from page_objects.base_page import BasePage
# # POM : its a design pattern used in test automation to create an abstraction layer for web pages. from UI.
# # every web page / component  is represented by a class .  that class holds locators + methods for interacting with those elements/ page content.
# #tests call those mthods instead of direct manipulation of selectors.
# class TestLanguageFallback:
#     '''Section 17: Language Fallback & Coverage Tests'''
    
#     @pytest.mark.fallback
#     def test_fallback_chain(self, page, base_url):
#         page.goto(f"{base_url}?lang=xx-XX")
#         page.wait_for_load_state("networkidle")
#         # why to use : css classes may change.
#         # id : complex DOM structure would be hard to navigate.
#         # data-testid: would be applied for react , angular , vue etc ) its a special attribute added to HTML elements solely for testing purposes. playwrght provides a built in selector engine to target these elemetns easily and reliably.
#         assert page.locator('[data-testid="product-title"]').is_visible()
    
#     @pytest.mark.fallback
#     def test_missing_translation_handling(self, page, base_url):
#         page.goto(f"{base_url}?lang=en-US")
#         page.wait_for_load_state("networkidle")
#         content = page.content()
#         # fetches entire HTML content of the page as a string.
#         assert 'product.title' not in content
#         assert 'nav.home' not in content
    
#     @pytest.mark.fallback
#     def test_language_availability(self, page, base_url):
#         page.goto(base_url)
#         page.wait_for_load_state("networkidle")
#         page.click('[data-testid="locale-switcher"]')
#         options = page.locator('[data-testid^="locale-option-"]').all()
#         assert len(options) >= 5
