from playwright.sync_api import Locator, Page


class LoginPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    @property
    def username_input(self) -> Locator:
        return self.page.locator("#loginPanel input[name='username']")

    @property
    def password_input(self) -> Locator:
        return self.page.locator("#loginPanel input[name='password']")

    @property
    def submit_button(self) -> Locator:
        return self.page.locator("#loginPanel input[type='submit']")

    @property
    def error_heading(self) -> Locator:
        return self.page.get_by_role("heading", name="Error!")

    @property
    def accounts_overview_heading(self) -> Locator:
        return self.page.get_by_role("heading", name="Accounts Overview")

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.submit_button.click()
