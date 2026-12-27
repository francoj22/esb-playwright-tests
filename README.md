# ESB Networks Power Check — Playwright E2E Tests

Automated end-to-end UI tests built with **Python**, **Pytest**, and **Playwright** to verify the ESB Networks [Report a Fault / Check my Power Status](https://esbnetworks.ie) flow.
![Playwright ESB PowerCheck Test Run](docs/images/test-run.png)

> **Disclaimer:** These are **unofficial** test cases created for personal, educational, and portfolio purposes. This project is not affiliated with, endorsed by, or maintained by ESB Networks.

## What Is Tested

1. **Page Load & Initial Content (`test_power_status_page_loads`)**
   - Verifies the page title (`ESB Networks ... Report a Fault`), main heading (`Check my Power Status`), and introductory copy are rendered.
2. **Eircode & Phone Number Wizard Flow (`test_eircode_and_phone_form_inputs`)**
   - Dismisses the cookie consent banner if present.
   - Enters a valid Eircode (`D01 F5P2`) and advances to Step 2.
   - Locates the active telephone input inside `#enter-telephone`, enters a phone number, and verifies formatting tolerance.
3. **MPRN Lookup Toggle (`test_switch_to_mprn_lookup`)**
   - Clicks **"Try with MPRN instead"** and confirms the MPRN input field becomes visible.

## Prerequisites

- **Python** 3.10+
- **pip** (or `uv` / Poetry)

## Setup & Installation

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate

# 2. Install pytest and the official Playwright plugin
pip install pytest pytest-playwright

# 3. Install browser binaries (Chromium, Firefox, WebKit)
playwright install
