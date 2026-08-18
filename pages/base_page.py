"""Shared base class for every page object in the framework.

Domain page objects extend BasePage instead of duplicating page.goto /
heading-check boilerplate in every class.
"""
from __future__ import annotations

import re
from typing import Union

from playwright.sync_api import Page, Locator, expect


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def goto(self, path: str) -> None:
        self.page.goto(path)

    def expect_heading(self, text: Union[str, re.Pattern], level: str = "h1") -> None:
        expect(self.page.locator(level).first).to_contain_text(text)

    def expect_visible_text(self, text: str) -> None:
        expect(self.page.locator(f"text={text}")).to_be_visible()

    def click_button(self, name: str) -> None:
        self.page.get_by_role("button", name=name).click()

    def click_link(self, name: str) -> None:
        self.page.get_by_role("link", name=name).click()

    def button_by_name(self, name: str) -> Locator:
        return self.page.get_by_role("button", name=name)

    def link_by_name(self, name: str) -> Locator:
        return self.page.get_by_role("link", name=name)
