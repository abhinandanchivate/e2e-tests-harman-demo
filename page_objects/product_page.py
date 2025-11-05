from playwright.sync_api import Page, Locator
from .base_page import BasePage
from fixtures.i18n_fixture import LocaleConfig

class ProductPage(BasePage):
    def __init__(self, page: Page, locale_config: LocaleConfig):
        super().__init__(page, locale_config)
    
    def get_title(self) -> Locator:
        return self.page.locator('[data-testid="product-title"]')
    
    def get_price(self) -> Locator:
        return self.page.locator('[data-testid="product-price"]')
    
    def get_discount_badge(self) -> Locator:
        return self.page.locator('[data-testid="discount-badge"]')
    
    def get_stock_status(self) -> Locator:
        return self.page.locator('[data-testid="stock-status"]')
    
    def get_gender_tag(self) -> Locator:
        return self.page.locator('[data-testid="gender-tag"]')
