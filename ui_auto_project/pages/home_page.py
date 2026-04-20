from base.base_page import BasePage
from playwright.sync_api import Page, expect

class HomePage(BasePage):
    URL = "/zycyai/home"

    def __init__(self, page: Page):
        super().__init__(page)

    def load(self):
        from config.settings import Settings
        self.navigate_to(f"{Settings.BASE_URL}{self.URL}")

    def click_treeitem_svg(self, name: str):
        self.human_delay(500, 1000)
        self.page.get_by_role("treeitem", name=name).locator("svg").click(timeout=self.timeout)

    def click_treeitem_path(self, name: str):
        self.human_delay(500, 1000)
        self.page.get_by_role("treeitem", name=name).locator("path").click(timeout=self.timeout)

    def click_text(self, text: str):
        self.human_delay(500, 1000)
        self.page.get_by_text(text).click(timeout=self.timeout)

    def expect_content(self, text: str):
        self.expect_text("#root", text)

    def click_reset_button(self):
        import re
        self.human_delay(500, 1000)
        self.page.locator("div").filter(has_text=re.compile(r"^重置$")).click(timeout=self.timeout)

    def click_menu_filter_first(self, menu_text: str):
        self.human_delay(500, 1000)
        self.page.locator("div").filter(has_text=menu_text).first.click(timeout=self.timeout)

    def click_canvas_point(self, x: int, y: int):
        self.click_canvas_at_position(x, y)

    def click_button_by_name(self, name: str):
        self.human_delay(500, 1000)
        self.page.get_by_role("button", name=name).first.click(timeout=self.timeout)

    def enter_enterprise_name(self, name: str):
        self.fill_input_safe("input[placeholder='请输入企业名称']", name)

    def click_search_button(self):
        self.human_delay(500, 1000)
        self.page.get_by_role("button", name="search 查询").first.click(timeout=self.timeout)

    def expect_table_content(self, text: str):
        expect(self.page.locator("tbody")).to_contain_text(text)

    def click_enterprise_button(self, enterprise_name: str):
        with self.page.expect_popup() as page_info:
            self.human_delay(500, 1000)
            self.page.get_by_role("button", name=enterprise_name).first.click(timeout=self.timeout)
        return page_info.value

    def verify_enterprise_view(self, page):
        expect(page.get_by_role("list")).to_contain_text("企业视图")

    def close_page(self, page):
        page.close()

    def click_pagination_button(self, direction: str):
        self.human_delay(500, 1000)
        self.page.get_by_role("button", name=direction).first.click(timeout=self.timeout)

    def enter_page_number(self, page_num: str):
        self.fill_input_safe("input[aria-label='跳至']", page_num)

    def press_enter(self):
        self.page.keyboard.press("Enter")

    def click_user_menu(self):
        self.human_delay(500, 1000)
        self.page.locator(".ant-space-item > img").first.click(timeout=self.timeout)

    def click_logout(self):
        self.human_delay(500, 1000)
        self.page.get_by_text("退出登录").click(timeout=self.timeout)
