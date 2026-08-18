from typing import Optional

from playwright.sync_api import expect

from pages.base_page import BasePage


class TrackingPage(BasePage):
    def open(self, booking_id: str, token: Optional[str] = None) -> None:
        query = f"id={booking_id}&token={token}" if token else f"id={booking_id}"
        self.goto(f"/booking/track?{query}")
        self.expect_heading("En Route to Breakdown")

    def expect_eta_visible(self) -> None:
        self.expect_visible_text("Estimated ETA")

    def expect_copy_link_button_visible(self) -> None:
        expect(self.button_by_name("Copy Live Tracking Link")).to_be_visible()

    def expect_back_to_status_hidden(self) -> None:
        expect(self.button_by_name("Back to Status")).not_to_be_visible()
