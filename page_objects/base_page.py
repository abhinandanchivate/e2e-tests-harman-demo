from playwright.sync_api import Page, Locator
from typing import Optional
from fixtures.i18n_fixture import LocaleConfig

class BasePage:
    def __init__(self, page: Page, locale_config: Optional[LocaleConfig] = None):
        self.page = page
        self.locale_config = locale_config
    
    def navigate_to(self, path: str = "/"):
        self.page.goto(f"http://localhost:5173{path}")
        self.page.wait_for_load_state("networkidle")
    
    def get_locale_switcher(self) -> Locator:
        return self.page.locator('[data-testid="locale-switcher"]')
    
    def switch_locale(self, locale_code: str):
        self.get_locale_switcher().click()
        self.page.locator(f'[data-testid="locale-option-{locale_code}"]').click()
        self.page.wait_for_load_state("networkidle")
    
    def get_current_locale(self) -> str:
        return self.page.evaluate("() => localStorage.getItem('preferredLocale')")
    
    def get_html_direction(self) -> str:
        return self.page.locator('html').get_attribute('dir') or 'ltr'
    
    def verify_direction(self, expected_direction: str) -> bool:
        return self.get_html_direction() == expected_direction
