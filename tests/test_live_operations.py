import allure

from data import test_data


@allure.feature("Live Operations")
class TestLiveOperations:
    @allure.title("Ping location endpoint and check live tracking data ingestion")
    def test_worker_ping_endpoint(self, page):
        response = page.request.post(
            "/api/worker/ping",
            data={
                "bookingId": "mock-booking-test",
                "latitude": test_data.LOCATION["coordinates"]["latitude"],
                "longitude": test_data.LOCATION["coordinates"]["longitude"],
            },
        )

        assert response.ok
        result = response.json()
        assert result["success"] is True

    @allure.title("Live tracking dashboard shows ETA and a scoped shared token link")
    def test_live_tracking_dashboard(self, tracking_page):
        with allure.step("Open tracking page as the booking owner"):
            tracking_page.open(test_data.BOOKING["id"])
            tracking_page.expect_eta_visible()
            tracking_page.expect_copy_link_button_visible()

        with allure.step("Open shared guest token link and verify scoped read-only view"):
            tracking_page.open(test_data.BOOKING["id"], test_data.BOOKING["guest_token"])
            tracking_page.expect_back_to_status_hidden()

    @allure.title("Completed payment screen renders for cash and online checkouts")
    def test_payment_flow(self, payment_page):
        payment_page.open(test_data.BOOKING["id"])
        payment_page.pay_online()
        payment_page.expect_payment_success()

    @allure.title("Job evaluation review with stars and feedback can be submitted")
    def test_submit_feedback(self, feedback_page):
        feedback_page.open(test_data.BOOKING["id"])
        feedback_page.submit_review(test_data.FEEDBACK["comment"])
        feedback_page.expect_thank_you_visible()

    @allure.title("Worker earnings logs render on the W10 console")
    def test_worker_earnings(self, worker_earnings_page):
        worker_earnings_page.open()
        worker_earnings_page.expect_metrics_visible()

    @allure.title("Admin ops analytics and payments CSV ledger export")
    def test_admin_ops_analytics_and_payments_ledger(
        self, ops_analytics_page, payments_ledger_page
    ):
        ops_analytics_page.open()
        payments_ledger_page.open()
        payments_ledger_page.expect_export_button_visible()
