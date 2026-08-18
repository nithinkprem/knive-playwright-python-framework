import re

from pages.base_page import BasePage


class AdminAnalyticsPage(BasePage):
    def expect_loaded(self) -> None:
        self.expect_heading("Operations Analytics")
        self.expect_visible_text("Active Shops")
        self.expect_visible_text("Total Searches")

    def go_to_shop_listings(self) -> None:
        self.click_link("Shop Listings")
        self.page.wait_for_url(re.compile(r"/admin/listings"))
