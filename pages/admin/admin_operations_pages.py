from playwright.sync_api import expect

from pages.base_page import BasePage


class BookingsBoardPage(BasePage):
    """Live Bookings Board (A8)."""

    def open(self) -> None:
        self.goto("/admin/bookings")
        self.expect_heading("Live Bookings Board")

    def expect_status_columns_visible(self) -> None:
        self.expect_visible_text("Matching / Searching")
        self.expect_visible_text("Assigned Partner")
        self.expect_visible_text("Completed Jobs")


class OpsAnalyticsPage(BasePage):
    """Ops Performance Dashboard (A9)."""

    def open(self) -> None:
        self.goto("/admin/ops-analytics")
        self.expect_heading("Ops Performance Dashboard")
        self.expect_visible_text("Completion Rate")


class PaymentsLedgerPage(BasePage):
    """Payments & Payouts Ledger (A10)."""

    def open(self) -> None:
        self.goto("/admin/payments")
        self.expect_heading("Payments & Payouts Ledger")

    def expect_export_button_visible(self) -> None:
        expect(self.button_by_name("Export Ledger to CSV")).to_be_visible()


class AdminConfigPages(BasePage):
    """Super Admin configuration panels (A11-A15)."""

    def open_cities(self) -> None:
        self.goto("/admin/cities")
        self.expect_heading("City configurations")

    def open_users(self) -> None:
        self.goto("/admin/users")
        self.expect_heading("Operator User Directory")

    def open_memberships(self) -> None:
        self.goto("/admin/memberships")
        self.expect_heading("Assistance Subscriptions")

    def open_diagnoses(self) -> None:
        self.goto("/admin/diagnoses")
        self.expect_heading("AI Diagnoses logs")

    def open_emergencies(self) -> None:
        self.goto("/admin/emergencies")
        self.expect_heading("SOS Emergency Logs")
