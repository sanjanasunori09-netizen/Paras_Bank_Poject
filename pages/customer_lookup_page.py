from playwright.sync_api import Locator, Page


class CustomerLookupPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> None:
        self.page.get_by_role("link", name="Forgot login info?").click()

    def field(self, name: str) -> Locator:
        return self.page.locator(f"#lookupForm [name='{name}']")

    @property
    def form(self) -> Locator:
        return self.page.locator("#lookupForm")

    @property
    def submit_button(self) -> Locator:
        return self.page.locator(
            "#lookupForm input[type='submit'][value='Find My Login Info']"
        )
