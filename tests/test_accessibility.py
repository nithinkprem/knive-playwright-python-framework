"""Real automated accessibility scans using axe-core, run against the
highest-traffic customer pages. This supplements (rather than replaces)
the manual landmark/focus checks in test_admin_actions.py, which verify
specific UX behaviors axe cannot assert on its own.
"""
import allure
from axe_playwright_python.sync_playwright import Axe

axe = Axe()


@allure.feature("Accessibility")
class TestAccessibility:
    @allure.title("Home page has no critical WCAG 2.0/2.1 A/AA violations")
    def test_home_page_accessibility(self, page):
        page.goto("/")
        results = axe.run(page)
        assert results.violations_count == 0, results.generate_report()

    @allure.title("Admin analytics dashboard has no critical WCAG 2.0/2.1 A/AA violations")
    def test_admin_analytics_accessibility(self, admin_authed_page):
        results = axe.run(admin_authed_page)
        assert results.violations_count == 0, results.generate_report()
