import random
import time
from playwright.sync_api import Page, expect
from config.settings import Settings

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.timeout = Settings.TIMEOUT

    def navigate_to(self, url: str):
        self.page.goto(url, timeout=self.timeout, wait_until="networkidle")

    def wait_for_selector(self, selector: str, state: str = "visible"):
        self.page.wait_for_selector(selector, state=state, timeout=self.timeout)

    def wait_for_page_load(self):
        self.page.wait_for_load_state("networkidle", timeout=self.timeout)

    def human_delay(self, min_ms: int = 500, max_ms: int = 1500):
        delay = random.uniform(min_ms / 1000, max_ms / 1000)
        time.sleep(delay)

    def click_element(self, selector: str):
        self.wait_for_selector(selector, "visible")
        self.page.locator(selector).click(timeout=self.timeout)

    def click_element_safe(self, selector: str):
        self.page.wait_for_selector(selector, state="visible", timeout=self.timeout)
        self.human_delay(300, 800)
        self.page.locator(selector).click(timeout=self.timeout)

    def fill_input(self, selector: str, value: str):
        self.wait_for_selector(selector, "visible")
        self.page.locator(selector).fill(value, timeout=self.timeout)

    def fill_input_safe(self, selector: str, value: str):
        self.page.wait_for_selector(selector, state="visible", timeout=self.timeout)
        self.human_delay(200, 500)
        self.page.locator(selector).fill(value, timeout=self.timeout)

    def check_checkbox(self, selector: str):
        self.page.locator(selector).check(timeout=self.timeout)

    def expect_text(self, selector: str, text: str):
        expect(self.page.locator(selector)).to_contain_text(text, timeout=self.timeout)

    def click_canvas_at_position(self, x: int, y: int):
        self.page.locator("canvas").click(position={"x": x, "y": y})

    def press_key(self, selector: str, key: str):
        self.page.locator(selector).press(key, timeout=self.timeout)

    def close_page(self):
        self.page.close()
