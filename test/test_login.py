import os

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


_AUTH_TESTS_ENABLED = os.environ.get("PARABANK_RUN_AUTH_TESTS") == "1"
CUSTOMER_CREDENTIALS = {
    "username": os.environ.get("PARABANK_USERNAME"),
    "password": os.environ.get("PARABANK_PASSWORD"),
}

pytestmark = [
    pytest.mark.auth,
    pytest.mark.skipif(
        not _AUTH_TESTS_ENABLED,
        reason="Set PARABANK_RUN_AUTH_TESTS=1 to submit login attempts.",
    ),
]


@pytest.mark.parametrize(
    ("username", "password"),
    [
        pytest.param("", "", id="both-fields-empty"),
        pytest.param("", "pytest-test-password", id="username-empty"),
        pytest.param("pytest-test-user", "", id="password-empty"),
        pytest.param(
            "pytest_nonexistent_user_for_login_test",
            "pytest-invalid-password",
            id="unknown-username-and-password",
        ),
    ],
)
def test_login_rejects_invalid_or_incomplete_credentials(page, username, password):
    login_page = LoginPage(page)
    login_page.login(username, password)

    expect(login_page.error_heading).to_be_visible()
    expect(page.locator("#rightPanel")).to_contain_text(
        "The username and password could not be verified."
    )


def test_login_accepts_configured_valid_credentials(page):
    username = CUSTOMER_CREDENTIALS["username"]
    password = CUSTOMER_CREDENTIALS["password"]
    if not username or not password:
        pytest.skip(
            "Set PARABANK_USERNAME and PARABANK_PASSWORD to run the positive login test."
        )

    login_page = LoginPage(page)
    login_page.login(username, password)

    expect(login_page.accounts_overview_heading).to_be_visible()
