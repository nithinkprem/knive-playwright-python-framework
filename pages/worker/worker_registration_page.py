from playwright.sync_api import expect

from pages.base_page import BasePage


class WorkerRegistrationPage(BasePage):
    def open(self) -> None:
        self.goto("/worker/register")
        self.expect_heading("Worker Registration")

    def fill_partner_details(
        self, name: str, phone: str, vehicle_type: str, plate: str
    ) -> None:
        self.page.fill('input[placeholder="Rasheed P. K."]', name)
        self.page.fill('input[placeholder="9876543210"]', phone)
        self.page.fill('input[placeholder="Pickup Van"]', vehicle_type)
        self.page.fill('input[placeholder="KL-11-AA-1234"]', plate)
        self.click_button("Next: Services")
        self.expect_visible_text("Step 2: Services")

    def set_service_pricing(self, base_price: str) -> None:
        tyre_checkbox = self.page.locator('input[type="checkbox"]').first
        expect(tyre_checkbox).to_be_checked()
        self.page.fill('input[type="number"]', base_price)
        self.click_button("Next: Verify")
        self.expect_visible_text("Step 3: Documents")

    def expect_document_upload_step_visible(self) -> None:
        self.expect_visible_text("Upload License")
        expect(self.button_by_name("Finish Register")).to_be_visible()
