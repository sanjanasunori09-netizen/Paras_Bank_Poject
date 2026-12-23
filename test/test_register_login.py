import os
import secrets

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage


_REGISTRATION_TEST_ENABLED = (
    os.environ.get("PARABANK_RUN_REGISTRATION_TEST") == "1"
)

pytestmark = [
    pytest.mark.registration,
    pytest.mark.skipif(
        not _REGISTRATION_TEST_ENABLED,
        reason=(
            "Set PARABANK_RUN_REGISTRATION_TEST=1 to create an account "
            "on the configured ParaBank environment."
        ),
    ),
]


def test_register_generated_user_and_log_in(page):
    credentials = {
        "username": "QATest" + secrets.token_hex(12),
        "password": "Pb!" + secrets.token_urlsafe(18),
    }
    registration_fields = {
        "customer.firstName": "Demo",
        "customer.lastName": "Tester",
        "customer.address.street": "100 Demo Street",
        "customer.address.city": "Testville",
        "customer.address.state": "CA",
        "customer.address.zipCode": "90210",
        "customer.phoneNumber": "555-0100",
        "customer.ssn": "000-00-0000",
        "customer.username": credentials["username"],
        "customer.password": credentials["password"],
        "repeatedPassword": credentials["password"],
    }

    registration_page = RegistrationPage(page)
    registration_page.open()
    registration_page.register(registration_fields)

    registration_result = page.locator("#rightPanel").inner_text()
    assert "This username already exists." not in registration_result, (
        "ParaBank rejected the generated username as already existing."
    )
    assert "Your account was created successfully" in registration_result, (
        "ParaBank did not confirm successful registration."
    )
    print(f"TEST_USERNAME={credentials['username']}")
    print(f"TEST_PASSWORD={credentials['password']}")

    page.get_by_role("link", name="Log Out", exact=True).click()
    login_page = LoginPage(page)
    login_page.login(credentials["username"], credentials["password"])

    expect(login_page.accounts_overview_heading).to_be_visible(
        timeout=20000
    )
