import re

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class AdminLoginPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.bypass_button = page.get_by_role(
            "button", name="Simulate Mock Admin Bypass"
        )

    def open(self) -> None:
        self.goto("/admin/login")
        self.expect_heading("Admin Back Office")

    def sign_in_with_mock_bypass(self) -> None:
        expect(self.bypass_button).to_be_visible()
        self.bypass_button.click()
        self.page.wait_for_url(re.compile(r"/admin/analytics"))
