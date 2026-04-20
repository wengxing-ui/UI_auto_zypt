from pages.login_page import LoginPage
from pages.home_page import HomePage
from config.settings import Settings

class HomeHandle:
    def __init__(self, page):
        self.login_page = LoginPage(page)
        self.home_page = HomePage(page)

    def login(self, username: str = None, password: str = None):
        username = username or Settings.USERNAME
        password = password or Settings.PASSWORD
        
        self.login_page.load()
        self.login_page.enter_username(username)
        self.login_page.enter_password(password)
        self.login_page.check_remember_account()
        self.login_page.click_login()
        self.login_page.verify_login_success()

    def expand_tree_node(self, node_name: str, element_type: str = "svg"):
        if element_type == "path":
            self.home_page.click_treeitem_path(node_name)
        else:
            self.home_page.click_treeitem_svg(node_name)

    def select_tree_leaf(self, leaf_name: str):
        self.home_page.click_text(leaf_name)

    def verify_content(self, expected_text: str):
        self.home_page.expect_content(expected_text)

    def reset_search(self):
        self.home_page.click_reset_button()
        self.home_page.click_button_by_name("全国")

    def select_menu(self, menu_name: str):
        self.home_page.click_menu_filter_first(menu_name)
        self.home_page.click_button_by_name("全国")

    def click_canvas_point(self, x: int, y: int):
        self.home_page.click_canvas_point(x, y)

    def click_button(self, button_name: str):
        self.home_page.click_button_by_name(button_name)

    def search_enterprise(self, enterprise_name: str):
        self.home_page.enter_enterprise_name(enterprise_name)
        self.home_page.click_search_button()

    def verify_table_content(self, expected_text: str):
        self.home_page.expect_table_content(expected_text)

    def open_enterprise_detail(self, enterprise_name: str):
        return self.home_page.click_enterprise_button(enterprise_name)

    def verify_enterprise_view(self, page):
        self.home_page.verify_enterprise_view(page)

    def close_detail_page(self, page):
        self.home_page.close_page(page)

    def navigate_pagination(self, direction: str):
        self.home_page.click_pagination_button(direction)

    def navigate_to_page(self, page_num: str):
        self.home_page.enter_page_number(page_num)
        self.home_page.press_enter()

    def logout(self):
        self.home_page.click_user_menu()
        self.home_page.click_logout()
        self.login_page.verify_logout_success()
