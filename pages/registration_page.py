from playwright.sync_api import Locator, Page


class RegistrationPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> None:
        self.page.get_by_role("link", name="Register", exact=True).click()

    def field(self, name: str) -> Locator:
        return self.page.locator(f"#customerForm [name='{name}']")

    @property
    def form(self) -> Locator:
        return self.page.locator("#customerForm")

    @property
    def submit_button(self) -> Locator:
        return self.page.locator("#customerForm input[type='submit']")

    def register(self, values: dict[str, str]) -> None:
        for name, value in values.items():
            self.field(name).fill(value)
        self.submit_button.click()
