from pages.base_page import BasePage


class FeedbackPage(BasePage):
    def open(self, booking_id: str) -> None:
        self.goto(f"/booking/feedback?id={booking_id}")
        self.expect_heading("Rate Responding Driver")

    def submit_review(self, comment: str) -> None:
        self.page.fill('textarea[placeholder*="How was the mechanic"]', comment)
        self.click_button("Submit Evaluation")

    def expect_thank_you_visible(self) -> None:
        self.expect_visible_text("Thank You")
