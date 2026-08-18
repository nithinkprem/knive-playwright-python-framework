from playwright.sync_api import Dialog, expect

from pages.base_page import BasePage


class MembershipPage(BasePage):
    def open_plans(self) -> None:
        self.goto("/membership/plans")
        self.expect_heading("Choose Assistance Plan")

    def subscribe(self, plan_label: str) -> None:
        self.click_button(plan_label)
        self.page.wait_for_url("**/membership/status")

    def expect_active_plan(self, plan_name: str) -> None:
        expect(self.page.locator("h3")).to_contain_text(plan_name)
        expect(self.page.locator("text=usage_counter")).not_to_be_visible()

    def cancel_membership(self) -> None:
        def handle_dialog(dialog: Dialog) -> None:
            assert "Are you sure" in dialog.message
            dialog.accept()

        self.page.once("dialog", handle_dialog)
        self.click_button("Cancel Membership Renewal")
        self.expect_visible_text("renewal is cancelled")
