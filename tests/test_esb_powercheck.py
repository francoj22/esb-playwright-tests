import re
from playwright.sync_api import Page, expect

URL = "https://powercheck.esbnetworks.ie/report-fault.html"

def test_power_status_page_loads(page: Page):
    page.goto(URL)

    expect(page).to_have_title(re.compile(r"ESB Networks.*Report a Fault", re.I))
    expect(
        page.get_by_role("heading", name=re.compile(r"Check my Power Status", re.I))
    ).to_be_visible()
    expect(
        page.get_by_text(re.compile(r"Check if your property is part of an outage", re.I))
    ).to_be_visible()

def test_eircode_and_phone_form_inputs(page: Page):
    page.goto(URL)

    # Dismiss cookie banner if visible
    cookie_btn = page.get_by_role("button", name=re.compile(r"Accept", re.I))
    if cookie_btn.is_visible():
        cookie_btn.click()

    # Step 1: Use a real Eircode (Dublin GPO) so the wizard advances to Step 2
    eircode_input = page.get_by_label(re.compile(r"Enter your Eircode", re.I)).or_(
        page.get_by_placeholder(re.compile(r"D01 PN65", re.I))
    ).filter(visible=True)
    eircode_input.fill("D01 F5P2")
    expect(eircode_input).to_have_value("D01 F5P2")
    eircode_input.press("Enter")

    # Click the visible OK / Next / Continue button
    page.get_by_role(
        "button", name=re.compile(r"OK|Next|Continue|Check|Submit", re.I)
    ).filter(visible=True).first.click()

    # Step 2: Wait for #enter-telephone, then target the actual editable phone input
    telephone_section = page.locator("#enter-telephone")
    expect(telephone_section).to_be_visible()

    phone_input = telephone_section.locator(
        "input:not([readonly]):not([disabled])"
    ).filter(visible=True).last

    phone_input.fill("86 238 4757")
    # Match digits ignoring any auto-formatting spaces added by the site's JS
    expect(phone_input).to_have_value(re.compile(r"86\s?238\s?4757"))

def test_switch_to_mprn_lookup(page: Page):
    page.goto(URL)

    mprn_toggle = page.get_by_role(
        "link", name=re.compile(r"Try with MPRN instead", re.I)
    ).filter(visible=True)

    expect(mprn_toggle).to_be_visible()
    mprn_toggle.click()

    mprn_input = page.get_by_label(re.compile(r"MPRN", re.I)).or_(
        page.get_by_placeholder(re.compile(r"MPRN", re.I))
    )
    expect(mprn_input.filter(visible=True)).to_be_visible()
