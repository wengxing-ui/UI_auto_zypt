import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(viewport={"width":1920,"height":920})
    page = context.new_page()
    page.goto("http://125.122.38.120:75/login")
    page.get_by_placeholder("用户名").click()
    page.get_by_placeholder("用户名").fill("w")
    page.get_by_placeholder("密码 ").click()
    page.get_by_placeholder("密码 ").fill("admin@#123")
    page.get_by_label("记住账号").check()
    page.get_by_role("button", name="登 录").click()
    expect(page.locator("#root")).to_contain_text("459396")
    page.get_by_role("treeitem", name="caret-down 下游：口腔器械销售及服务").locator("svg").click()
    page.get_by_role("treeitem", name="caret-down 延伸服务").locator("path").click()
    page.get_by_text("口腔整形").click()
    expect(page.locator("#root")).to_contain_text("856")
    page.locator("div").filter(has_text=re.compile(r"^重置$")).click()
    expect(page.locator("#root")).to_contain_text("7716")
    page.locator("div").filter(has_text=re.compile(r"^先进材料（铝）$")).first.click()
    expect(page.locator("#root")).to_contain_text("5126")
    page.locator("div").filter(has_text=re.compile(r"^重置$")).click()
    page.locator("canvas").click(position={"x":609,"y":469})
    expect(page.locator("#root")).to_contain_text("310")
    page.get_by_role("button", name="全国").click()
    page.locator("canvas").click(position={"x":367,"y":259})
    expect(page.locator("#root")).to_contain_text("45")
    page.get_by_role("button", name="全国").click()
    page.locator("canvas").click(position={"x":618,"y":451})
    page.get_by_placeholder("请输入企业名称").click()
    page.get_by_placeholder("请输入企业名称").fill("四川")
    page.get_by_role("button", name="search 查询").click()
    expect(page.locator("tbody")).to_contain_text("四川乐达华鑫药用玻璃制品有限公司")
    with page.expect_popup() as page1_info:
        page.get_by_role("button", name="四川巧盒物联科技有限公司").click()
    page1 = page1_info.value
    expect(page1.get_by_role("list")).to_contain_text("企业视图")
    page1.close()
    page.get_by_role("button", name="right").click()
    page.get_by_role("button", name="right").click()
    page.get_by_role("button", name="left").click()
    expect(page.locator("tbody")).to_contain_text("四川翠宏食品有限公司")
    page.get_by_label("跳至").click()
    page.get_by_label("跳至").fill("10")
    page.get_by_label("跳至").press("Enter")
    expect(page.locator("tbody")).to_contain_text("四川雅齐医疗科技有限公司")
    page.locator(".ant-space-item > img").click()
    page.get_by_text("退出登录").click()
    expect(page.locator("#root")).to_contain_text("欢迎登录")

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
