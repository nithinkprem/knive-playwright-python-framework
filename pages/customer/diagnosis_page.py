from playwright.sync_api import expect

from pages.base_page import BasePage


class ImageDiagnosisPage(BasePage):
    def open(self) -> None:
        self.goto("/diagnose/image")
        self.expect_heading("Snapshot Issue Diagnosis")

    def upload_image(self, file_name: str) -> None:
        with self.page.expect_file_chooser() as fc_info:
            self.page.locator('span:has-text("choose file")').click()
        file_chooser = fc_info.value
        file_chooser.set_files(
            {
                "name": file_name,
                "mimeType": "image/jpeg",
                "buffer": b"fake-image-bytes",
            }
        )

    def expect_diagnosis_result(self, defect_label: str) -> None:
        expect(self.page.locator("text=Confidence score")).to_be_visible(timeout=6000)
        self.expect_visible_text(defect_label)

    def confirm_and_book_rescue(self) -> None:
        self.click_button("Confirm & Book Rescue")


class AudioDiagnosisPage(BasePage):
    def open(self) -> None:
        self.goto("/diagnose/audio")
        self.expect_heading("Engine Noise diagnostics")

    def record_noise(self) -> None:
        self.click_button("Record Noise")

    def expect_diagnosis_result(self, label: str, timeout: int = 7000) -> None:
        expect(self.page.locator(f"text={label}")).to_be_visible(timeout=timeout)

    def confirm_and_book_rescue(self) -> None:
        self.click_button("Confirm & Book Rescue")
