from base.base_page import BasePage
from playwright.sync_api import Page

class LoginPage(BasePage):
    URL = "/login"

    def __init__(self, page: Page):
        super().__init__(page)

    def load(self):
        from config.settings import Settings
        self.navigate_to(f"{Settings.BASE_URL}{self.URL}")

    def enter_username(self, username: str):
        self.human_delay(500, 1000)
        self.page.get_by_placeholder("用户名").fill(username)

    def enter_password(self, password: str):
        self.human_delay(500, 1000)
        self.page.get_by_placeholder("密码 ").fill(password)

    def check_remember_account(self):
        self.human_delay(500, 1000)
        self.page.get_by_label("记住账号").check()

    def click_login(self):
        self.human_delay(500, 1000)
        self.page.get_by_role("button", name="登 录").click(timeout=self.timeout)

    def verify_login_success(self):
        self.wait_for_page_load()
        self.expect_text("#root", "459396")

    def verify_logout_success(self):
        self.expect_text("#root", "欢迎登录")
