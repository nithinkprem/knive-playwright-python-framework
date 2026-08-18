from pages.base_page import BasePage


class WorkerDashboardPage(BasePage):
    def open(self) -> None:
        self.goto("/worker/dashboard")
        self.expect_heading("Duty Control Panel")

    def expect_off_duty(self) -> None:
        self.expect_visible_text("Offline - Off Duty")

    def go_online(self) -> None:
        self.click_button("Go Online")
        self.expect_visible_text("Online - Receiving Calls")


class WorkerEarningsPage(BasePage):
    def open(self) -> None:
        self.goto("/worker/earnings")
        self.expect_heading("Earnings & Payouts")

    def expect_metrics_visible(self) -> None:
        self.expect_visible_text("Gross Billings")
        self.expect_visible_text("Platform Cut")
