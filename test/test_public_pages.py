import pytest
from playwright.sync_api import expect

from pages.customer_lookup_page import CustomerLookupPage
from pages.registration_page import RegistrationPage


@pytest.mark.smoke
def test_home_page_displays_customer_login(page):
    assert "ParaBank" in page.title()
    expect(page.get_by_role("heading", name="Customer Login")).to_be_visible()
    expect(page.locator("#loginPanel input[name='username']")).to_be_visible()
    expect(page.locator("#loginPanel input[name='password']")).to_be_visible()
    expect(page.locator("#loginPanel input[type='submit']")).to_be_visible()


@pytest.mark.smoke
def test_registration_form_is_available(page):
    registration_page = RegistrationPage(page)
    registration_page.open()

    expect(registration_page.form).to_be_visible()
    for field in (
        "customer.firstName",
        "customer.lastName",
        "customer.address.street",
        "customer.address.city",
        "customer.address.state",
        "customer.address.zipCode",
        "customer.phoneNumber",
        "customer.ssn",
        "customer.username",
        "customer.password",
        "repeatedPassword",
    ):
        expect(registration_page.field(field)).to_be_visible()


@pytest.mark.smoke
def test_customer_lookup_form_is_available(page):
    lookup_page = CustomerLookupPage(page)
    lookup_page.open()

    expect(lookup_page.form).to_be_visible()
    for field in (
        "firstName",
        "lastName",
        "address.street",
        "address.city",
        "address.state",
        "address.zipCode",
        "ssn",
    ):
        expect(lookup_page.field(field)).to_be_visible()
    expect(lookup_page.submit_button).to_be_visible()


