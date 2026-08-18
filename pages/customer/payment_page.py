from playwright.sync_api import expect

from pages.base_page import BasePage


class PaymentPage(BasePage):
    def open(self, booking_id: str) -> None:
        self.goto(f"/booking/payment?id={booking_id}")
        self.expect_heading("Assistance Charge")
        self.expect_visible_text("Amount Due")

    def pay_online(self) -> None:
        self.click_button("Pay Online")
        expect(self.page.locator("h3")).to_contain_text("Knive Mock Gateway")
        self.click_button("Approve Payment")

    def expect_payment_success(self) -> None:
        self.expect_visible_text("Payment Successful!")
