import pytest
from playwright.sync_api import Playwright, Browser, BrowserContext, Page
from handles.home_handle import HomeHandle
from config.settings import Settings

@pytest.fixture(scope="session")
def playwright():
    """创建 Playwright 实例，整个测试会话共享"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser(playwright: Playwright):
    """创建浏览器实例，整个测试会话共享"""
    browser = playwright.chromium.launch(
        headless=Settings.HEADLESS,
        slow_mo=Settings.SLOW_MO  # 动作延迟，防止被识别为爬虫
    )
    yield browser
    browser.close()

@pytest.fixture(scope="session")
def context(browser: Browser):
    """创建浏览器上下文，整个测试会话共享"""
    # 获取系统屏幕尺寸用于最大化
    if Settings.WINDOW_MAXIMIZE:
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080}
        )
    else:
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080}
        )
    yield context
    context.close()

@pytest.fixture(scope="session")
def page(context: BrowserContext):
    """创建页面实例，整个测试会话共享"""
    page = context.new_page()
    if Settings.WINDOW_MAXIMIZE:
        # 使用 set_viewport_size 设置大尺寸，避免坐标定位问题
        page.set_viewport_size({"width": 1920, "height": 1080})
    yield page

@pytest.fixture(scope="session")
def logged_in_home_handle(page: Page):
    """登录后的 HomeHandle，整个测试会话共享登录状态"""
    handle = HomeHandle(page)
    handle.login()
    yield handle

@pytest.fixture(scope="function")
def home_handle(page: Page):
    """每个测试用例独立的 HomeHandle"""
    return HomeHandle(page)