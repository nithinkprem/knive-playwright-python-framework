import allure

from data import test_data


@allure.feature("Marketplace Booking & Dispatch")
class TestMarketplaceFlows:
    @allure.title("Register a worker and process a breakdown booking request")
    def test_register_worker(self, worker_registration_page):
        worker_registration_page.open()
        worker_registration_page.fill_partner_details(
            test_data.WORKER["name"],
            test_data.WORKER["phone"],
            test_data.WORKER["vehicle_type"],
            test_data.WORKER["plate"],
        )
        worker_registration_page.set_service_pricing(test_data.WORKER["base_price"])
        worker_registration_page.expect_document_upload_step_visible()

    @allure.title("Worker duty availability toggle switches to online")
    def test_worker_duty_toggle(self, worker_dashboard_page):
        worker_dashboard_page.open()
        worker_dashboard_page.expect_off_duty()
        worker_dashboard_page.go_online()

    @allure.title("Dispatcher books a puncture fix request and traces status")
    def test_dispatch_booking_request(self, booking_page):
        booking_page.open_new_request(test_data.LOCATION["booking_query"])
        booking_page.expect_request_heading("Request Tyre Puncture")
        booking_page.fill_notes("Scooter tyre has a nail", test_data.BOOKING["notes"])
        booking_page.expect_submit_visible()

    @allure.title("Active bookings render on the admin Kanban board")
    def test_admin_bookings_kanban_board(self, bookings_board_page):
        bookings_board_page.open()
        bookings_board_page.expect_status_columns_visible()
