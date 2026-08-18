from pages.base_page import BasePage


class ContactsPage(BasePage):
    def open(self) -> None:
        self.goto("/contacts")
        self.expect_heading("Trusted Contacts")

    def add_contact(self, name: str, phone: str) -> None:
        self.page.fill('input[placeholder="e.g. Aswathy Nair"]', name)
        self.page.fill('input[placeholder="e.g. 9876543230"]', phone)
        self.click_button("Save Contact Details")

    def expect_contact_listed(self, name: str) -> None:
        self.expect_visible_text(name)


class EmergencyPage(BasePage):
    def open(self) -> None:
        self.goto("/emergency")
        self.expect_heading("Emergency SOS Desk")

    def trigger_sos(self) -> None:
        self.click_button("Trigger SOS")

    def expect_sos_active(self, contact_name: str) -> None:
        self.expect_visible_text("SOS Dispatch Active!")
        self.expect_visible_text(contact_name)
