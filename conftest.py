"""Shared pytest fixtures: every page object is available as a fixture, so
test functions just declare the ones they need as parameters instead of
instantiating page objects by hand.

Requires the `pytest-playwright` plugin, which provides the base `page`
fixture and the `--base-url` CLI option used across the suite.
"""
import pytest
from playwright.sync_api import Page

from pages.admin.admin_login_page import AdminLoginPage
from pages.admin.admin_analytics_page import AdminAnalyticsPage
from pages.admin.shop_listings_page import ShopListingsPage
from pages.admin.admin_operations_pages import (
    BookingsBoardPage,
    OpsAnalyticsPage,
    PaymentsLedgerPage,
    AdminConfigPages,
)
from pages.customer.home_page import HomePage
from pages.customer.results_page import ResultsPage, ShopDetailPage
from pages.customer.booking_page import BookingPage
from pages.customer.tracking_page import TrackingPage
from pages.customer.payment_page import PaymentPage
from pages.customer.feedback_page import FeedbackPage
from pages.customer.membership_page import MembershipPage
from pages.customer.diagnosis_page import ImageDiagnosisPage, AudioDiagnosisPage
from pages.customer.safety_pages import ContactsPage, EmergencyPage
from pages.customer.growth_pages import TravelPage, FleetPage
from pages.worker.worker_registration_page import WorkerRegistrationPage
from pages.worker.worker_dashboard_page import WorkerDashboardPage, WorkerEarningsPage


# ---------------------------------------------------------------------------
# Pre-authenticated admin session
# ---------------------------------------------------------------------------
@pytest.fixture
def admin_authed_page(page: Page) -> Page:
    """Signs in via the mock admin bypass before the test body runs, so
    admin-only tests don't each repeat the login flow."""
    login_page = AdminLoginPage(page)
    login_page.open()
    login_page.sign_in_with_mock_bypass()
    return page


# ---------------------------------------------------------------------------
# Admin page objects
# ---------------------------------------------------------------------------
@pytest.fixture
def admin_login_page(page: Page) -> AdminLoginPage:
    return AdminLoginPage(page)


@pytest.fixture
def admin_analytics_page(page: Page) -> AdminAnalyticsPage:
    return AdminAnalyticsPage(page)


@pytest.fixture
def shop_listings_page(page: Page) -> ShopListingsPage:
    return ShopListingsPage(page)


@pytest.fixture
def bookings_board_page(page: Page) -> BookingsBoardPage:
    return BookingsBoardPage(page)


@pytest.fixture
def ops_analytics_page(page: Page) -> OpsAnalyticsPage:
    return OpsAnalyticsPage(page)


@pytest.fixture
def payments_ledger_page(page: Page) -> PaymentsLedgerPage:
    return PaymentsLedgerPage(page)


@pytest.fixture
def admin_config_pages(page: Page) -> AdminConfigPages:
    return AdminConfigPages(page)


# ---------------------------------------------------------------------------
# Customer page objects
# ---------------------------------------------------------------------------
@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def results_page(page: Page) -> ResultsPage:
    return ResultsPage(page)


@pytest.fixture
def shop_detail_page(page: Page) -> ShopDetailPage:
    return ShopDetailPage(page)


@pytest.fixture
def booking_page(page: Page) -> BookingPage:
    return BookingPage(page)


@pytest.fixture
def tracking_page(page: Page) -> TrackingPage:
    return TrackingPage(page)


@pytest.fixture
def payment_page(page: Page) -> PaymentPage:
    return PaymentPage(page)


@pytest.fixture
def feedback_page(page: Page) -> FeedbackPage:
    return FeedbackPage(page)


@pytest.fixture
def membership_page(page: Page) -> MembershipPage:
    return MembershipPage(page)


@pytest.fixture
def image_diagnosis_page(page: Page) -> ImageDiagnosisPage:
    return ImageDiagnosisPage(page)


@pytest.fixture
def audio_diagnosis_page(page: Page) -> AudioDiagnosisPage:
    return AudioDiagnosisPage(page)


@pytest.fixture
def contacts_page(page: Page) -> ContactsPage:
    return ContactsPage(page)


@pytest.fixture
def emergency_page(page: Page) -> EmergencyPage:
    return EmergencyPage(page)


@pytest.fixture
def travel_page(page: Page) -> TravelPage:
    return TravelPage(page)


@pytest.fixture
def fleet_page(page: Page) -> FleetPage:
    return FleetPage(page)


# ---------------------------------------------------------------------------
# Worker page objects
# ---------------------------------------------------------------------------
@pytest.fixture
def worker_registration_page(page: Page) -> WorkerRegistrationPage:
    return WorkerRegistrationPage(page)


@pytest.fixture
def worker_dashboard_page(page: Page) -> WorkerDashboardPage:
    return WorkerDashboardPage(page)


@pytest.fixture
def worker_earnings_page(page: Page) -> WorkerEarningsPage:
    return WorkerEarningsPage(page)
