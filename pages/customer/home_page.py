import re

from playwright.sync_api import Page, Locator, expect

from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.address_input = page.locator('input[placeholder*="Type landmark"]')
        self.gps_location_button = page.get_by_role("button", name="GPS Location")

    def open(self) -> None:
        self.goto("/")
        expect(self.page).to_have_title(re.compile("Knive"))
        self.expect_heading("Stranded?")

    def locate_user(self) -> Locator:
        expect(self.gps_location_button).to_be_visible()
        self.gps_location_button.click()
        success_banner = self.page.locator("text=Location Set:")
        expect(success_banner).to_be_visible()
        return success_banner

    def select_category(self, category: str) -> None:
        category_button = self.button_by_name(category)
        expect(category_button).to_be_visible()
        category_button.click()
        self.page.wait_for_url(re.compile(r"/results"))

    def expect_structural_landmarks(self) -> None:
        expect(self.page.locator("header")).to_be_visible()
        expect(self.page.locator("main")).to_be_visible()
        expect(self.page.locator("footer")).to_be_visible()

    def expect_address_input_focusable(self) -> None:
        expect(self.address_input).to_be_visible()
        self.address_input.focus()
        expect(self.address_input).to_be_focused()

    def expect_gps_button_has_role(self) -> None:
        expect(self.gps_location_button).to_have_role("button")
