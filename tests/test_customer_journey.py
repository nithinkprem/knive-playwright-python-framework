import allure

from data import test_data


@allure.feature("Customer Journey")
class TestCustomerJourney:
    @allure.title("Locate user and search tyre puncture shops in Calicut")
    def test_locate_user_and_search_tyre_puncture_shops(
        self, home_page, results_page, shop_detail_page
    ):
        with allure.step("Visit home page and verify brand header"):
            home_page.open()

        with allure.step("Locate user via mock geolocation fallback"):
            banner = home_page.locate_user()
            banner.wait_for()

        with allure.step("Select the Tyre Puncture category"):
            home_page.select_category(test_data.CATEGORIES["tyre_puncture"])

        with allure.step("Verify results directory and shop card"):
            results_page.expect_directory_loaded("Tyre Puncture Directory")
            results_page.expect_call_button_links_to_tel()

        with allure.step("Open shop detail page and verify content"):
            results_page.open_shop(test_data.SHOP["name"])
            shop_detail_page.expect_loaded(test_data.SHOP["name"])
            shop_detail_page.expect_credentials_visible()
            shop_detail_page.expect_ratings_section_visible()
