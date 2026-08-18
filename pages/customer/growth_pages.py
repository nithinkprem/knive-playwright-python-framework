from pages.base_page import BasePage


class TravelPage(BasePage):
    def open(self) -> None:
        self.goto("/travel")
        self.expect_heading("Travel Mode Search")

    def search_route(self, from_place: str, to_place: str) -> None:
        self.page.fill('input[placeholder="e.g. Palayam, Kozhikode"]', from_place)
        self.page.fill('input[placeholder="e.g. Beypore Beach, Calicut"]', to_place)
        self.click_button("Scan Providers Along Route")

    def expect_result_visible(self, shop_name: str) -> None:
        self.expect_visible_text(shop_name)


class FleetPage(BasePage):
    def open(self) -> None:
        self.goto("/fleet")
        self.expect_heading("Fleet Operations Console")

    def add_vehicle(self, plate: str, make: str, model: str, expiry: str) -> None:
        self.page.fill('input[placeholder="KL-11-AA-5555"]', plate)
        self.page.fill('input[placeholder="Tata"]', make)
        self.page.fill('input[placeholder="Ace Gold"]', model)
        self.page.fill('input[id="v-expiry"]', expiry)
        self.click_button("Save Vehicle")

    def expect_vehicle_listed(self, plate: str) -> None:
        self.expect_visible_text(plate)
