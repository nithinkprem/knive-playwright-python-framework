import allure


@allure.feature("Admin")
class TestAdminActions:
    @allure.title("Sign in via mock bypass and manage the shop directory")
    def test_sign_in_with_mock_bypass_and_manage_shop_directory(
        self, admin_authed_page, admin_analytics_page, shop_listings_page
    ):
        with allure.step("Land on Operations Analytics after bypass sign-in"):
            admin_analytics_page.expect_loaded()

        with allure.step("Navigate to Shop Listings directory"):
            admin_analytics_page.go_to_shop_listings()
            shop_listings_page.expect_loaded()

        with allure.step("Open the Add New Shop form"):
            shop_listings_page.open_new_shop_form()
            shop_listings_page.expect_new_shop_form_visible()

    @allure.title("Basic accessibility guidelines (semantic & keyboard-nav check)")
    def test_basic_accessibility_semantic_and_keyboard_nav(self, home_page):
        with allure.step("Visit home page"):
            home_page.goto("/")

        with allure.step("Verify landmark structure (header/main/footer)"):
            home_page.expect_structural_landmarks()

        with allure.step("Verify form controls are keyboard-focusable"):
            home_page.expect_address_input_focusable()

        with allure.step("Verify interactive elements expose correct roles"):
            home_page.expect_gps_button_has_role()
