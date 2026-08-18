# Knive — Python + Playwright E2E Automation Framework

Page-Object-Model based end-to-end test suite for **Knive**, a roadside-assistance
marketplace connecting stranded drivers with nearby mechanics/tyre-puncture shops.
This is the Python (`pytest-playwright`) counterpart of the TypeScript framework —
same architecture and coverage, different language, so it doubles as proof of
cross-language test automation ability (matches "Python & Java Test Automation"
on the resume).

## Architecture

```
conftest.py                # Root fixtures: every page object wired up as a
                            # pytest fixture, plus admin_authed_page for
                            # pre-authenticated admin tests
pages/
  base_page.py               # Shared navigation/assertion helpers
  admin/                      # Login, analytics, listings, bookings board,
                               # ops analytics, payments ledger, config panels
  customer/                   # Home, results, shop detail, booking, tracking,
                               # payment, feedback, membership, diagnosis, safety
  worker/                     # Registration, duty dashboard, earnings
data/
  test_data.py                 # Centralized test data — no magic strings in specs
tests/
  test_admin_actions.py
  test_accessibility.py         # Automated axe-core WCAG scans
  test_customer_journey.py
  test_live_operations.py
  test_marketplace_flows.py
  test_phase4_growth.py
.github/workflows/
  playwright.yml                 # CI: runs on push/PR, uploads HTML + Allure reports
pytest.ini                        # Test discovery, base URL, screenshot/video/trace config
```

**Design principles:**
- **Page Object Model** — every test calls page-object methods, never raw
  `page.locator(...)`. A UI change only requires updating the page object.
- **Fixtures over setup boilerplate** — `conftest.py` exposes every page object
  as a fixture; admin tests receive an already-authenticated page via
  `admin_authed_page` instead of repeating the bypass-login flow.
- **Centralized test data** — booking IDs, phone numbers, and copy strings live
  in `data/test_data.py`.
- **`allure.step()` for readability** — multi-stage journeys are broken into
  named steps that show up individually in the Allure report (Python's
  equivalent of Playwright JS's `test.step()`).

## What's covered

| Spec file | Role | Flows |
|---|---|---|
| `test_admin_actions.py` | Admin | Bypass sign-in, shop directory, add-shop form, semantic/keyboard-nav check |
| `test_accessibility.py` | — | Automated WCAG 2.0/2.1 A/AA scans (axe-core) on home + admin dashboard |
| `test_customer_journey.py` | Customer | Geolocation, category search, results, shop detail |
| `test_live_operations.py` | Customer/Worker/Admin | Worker ping API, live tracking + shared token link, payment (mock gateway), feedback, worker earnings, ops analytics, payments ledger |
| `test_marketplace_flows.py` | Worker/Admin | Worker registration, duty toggle, booking dispatch, admin Kanban board |
| `test_phase4_growth.py` | Customer/Admin | Membership subscribe/cancel, AI image + audio diagnosis handoff, SOS + trusted contacts, travel route search, fleet management, admin config panels |

## Accessibility testing

`test_accessibility.py` runs automated [axe-core](https://github.com/dequelabs/axe-core)
scans (via `axe-playwright-python`) against WCAG 2.0/2.1 A and AA rules and
fails the build on any violation, with a readable report generated on failure.
The semantic/landmark check in `test_admin_actions.py` is kept as a separate,
narrower UX assertion rather than being presented as full a11y coverage.

## Getting started

```bash
python -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate

pip install -r requirements.txt
playwright install --with-deps

# point at your running app (defaults to http://localhost:3000, set in pytest.ini)
pytest --base-url http://localhost:3000

pytest tests/test_admin_actions.py           # run just the admin spec
pytest tests/test_accessibility.py            # run just the accessibility scans
pytest --headed                                # run with a visible browser
pytest -k "customer"                            # run tests matching a keyword
pytest --alluredir=allure-results               # generate Allure results
allure serve allure-results                      # view the Allure report
```

## CI

Every push/PR to `main` runs the full suite via GitHub Actions
(`.github/workflows/playwright.yml`), which installs Playwright browsers, runs
`pytest`, and uploads the HTML report and Allure results as build artifacts.

## Notes on test data

Admin/worker sessions in this app use a mock-bypass button rather than real
auth, and several flows (AI diagnosis, geolocation) are backed by mocked
responses. This is expected for a demo/staging build — see `data/test_data.py`
for the mock IDs and tokens the suite relies on.
