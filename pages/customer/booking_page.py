from playwright.sync_api import expect

from pages.base_page import BasePage


class BookingPage(BasePage):
    def open_new_request(self, query: str) -> None:
        self.goto(f"/booking/new?{query}")

    def expect_request_heading(self, text: str) -> None:
        self.expect_heading(text)

    def fill_notes(self, placeholder_fragment: str, notes: str) -> None:
        self.page.fill(f'textarea[placeholder*="{placeholder_fragment}"]', notes)

    def expect_submit_visible(self) -> None:
        expect(self.button_by_name("Submit Request")).to_be_visible()

    def expect_prefilled_from_diagnosis(self) -> None:
        self.page.wait_for_url("**/booking/new**")
        expect(self.page.locator("text=Pre-filled with AI").first).to_be_visible()
