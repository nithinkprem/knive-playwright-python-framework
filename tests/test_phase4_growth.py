import allure

from data import test_data


@allure.feature("Growth & Differentiation")
class TestPhase4Growth:
    @allure.title("Membership plan subscription and cancellation")
    def test_membership_subscribe_and_cancel(self, membership_page):
        membership_page.open_plans()
        membership_page.subscribe(test_data.MEMBERSHIP["plan_label"])
        membership_page.expect_active_plan(test_data.MEMBERSHIP["plan_name"])
        membership_page.cancel_membership()

    @allure.title("AI image diagnosis hands off to a pre-filled booking")
    def test_image_diagnosis_handoff(self, image_diagnosis_page, booking_page):
        image_diagnosis_page.open()
        image_diagnosis_page.upload_image(test_data.DIAGNOSIS["image_file"])
        image_diagnosis_page.expect_diagnosis_result(test_data.DIAGNOSIS["image_defect"])
        image_diagnosis_page.confirm_and_book_rescue()
        booking_page.expect_prefilled_from_diagnosis()

    @allure.title("Acoustic engine-noise diagnosis hands off to a pre-filled booking")
    def test_audio_diagnosis_handoff(self, audio_diagnosis_page, booking_page):
        audio_diagnosis_page.open()
        audio_diagnosis_page.record_noise()
        audio_diagnosis_page.expect_diagnosis_result(test_data.DIAGNOSIS["audio_defect"])
        audio_diagnosis_page.confirm_and_book_rescue()
        booking_page.expect_prefilled_from_diagnosis()

    @allure.title("Add a trusted contact and trigger an SOS panic alert")
    def test_trusted_contact_and_sos(self, contacts_page, emergency_page):
        contacts_page.open()
        contacts_page.add_contact(test_data.CONTACTS["name"], test_data.CONTACTS["phone"])
        contacts_page.expect_contact_listed(test_data.CONTACTS["name"])

        emergency_page.open()
        emergency_page.trigger_sos()
        emergency_page.expect_sos_active(test_data.CONTACTS["name"])

    @allure.title("Search providers along a travel route")
    def test_travel_route_search(self, travel_page):
        travel_page.open()
        travel_page.search_route(
            test_data.TRAVEL["from_place"], test_data.TRAVEL["to_place"]
        )
        travel_page.expect_result_visible(test_data.TRAVEL["expected_shop"])

    @allure.title("Register a fleet vehicle")
    def test_register_fleet_vehicle(self, fleet_page):
        fleet_page.open()
        fleet_page.add_vehicle(
            test_data.FLEET["plate"],
            test_data.FLEET["make"],
            test_data.FLEET["model"],
            test_data.FLEET["expiry"],
        )
        fleet_page.expect_vehicle_listed(test_data.FLEET["plate"])

    @allure.title("Super Admin configuration panels are reachable")
    def test_super_admin_config_panels(self, admin_config_pages):
        admin_config_pages.open_cities()
        admin_config_pages.open_users()
        admin_config_pages.open_memberships()
        admin_config_pages.open_diagnoses()
        admin_config_pages.open_emergencies()
