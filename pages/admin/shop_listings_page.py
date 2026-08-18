import re

from playwright.sync_api import expect

from pages.base_page import BasePage


class ShopListingsPage(BasePage):
    def expect_loaded(self) -> None:
        self.expect_heading("Calicut Shop Directory")
        self.expect_visible_text("Owner / Contact")

    def open_new_shop_form(self) -> None:
        self.click_button("Add New Shop")
        self.page.wait_for_url(re.compile(r"/admin/listings/new"))

    def expect_new_shop_form_visible(self) -> None:
        self.expect_heading("Add New Shop")
        expect(self.page.get_by_text("Shop Name")).to_be_visible()
        expect(self.button_by_name("Save Shop Listing")).to_be_visible()
