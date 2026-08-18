import re

from playwright.sync_api import Locator, expect

from pages.base_page import BasePage


class ResultsPage(BasePage):
    def expect_directory_loaded(self, directory_label: str) -> None:
        self.expect_visible_text(directory_label)

    def shop_card(self, shop_name: str) -> Locator:
        return self.page.locator(f"text={shop_name}")

    def open_shop(self, shop_name: str) -> None:
        card = self.shop_card(shop_name)
        expect(card).to_be_visible()
        card.click()

    def expect_call_button_links_to_tel(self) -> None:
        call_button = self.page.get_by_role("link", name="Call Shop").first
        expect(call_button).to_be_visible()
        expect(call_button).to_have_attribute("href", re.compile(r"^tel:"))


class ShopDetailPage(BasePage):
    def expect_loaded(self, shop_name: str) -> None:
        self.expect_heading(shop_name)

    def expect_credentials_visible(self) -> None:
        self.expect_visible_text("UPI Accepted")
        self.expect_visible_text("Mobile Mechanic Available")

    def expect_ratings_section_visible(self) -> None:
        expect(self.page.locator('h2:has-text("Ratings")')).to_be_visible()
