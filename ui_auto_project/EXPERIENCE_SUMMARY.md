# UI自动化框架建设经验总结

## 一、项目背景
基于 Playwright + pytest 构建企业级 UI 自动化测试框架，用于测试资阳数智化招商平台。

---

## 二、问题与解决方案汇总

### 1. 依赖库版本冲突问题

**问题描述**：
- 初始依赖版本存在兼容性问题，导致安装失败或运行时错误
- `pytest-playwright` 与 `pytest` 版本不兼容
- `allure-pytest` 与 pytest 8.1+ 存在兼容性问题

**解决方案**：
| 依赖库 | 推荐版本 | 说明 |
|--------|----------|------|
| playwright | 1.49.0 | 最新稳定版 |
| pytest | 8.2.0 | 核心测试框架 |
| pytest-playwright | 0.5.0 | 修复了 pytest 8.x 兼容性 |
| allure-pytest | 2.13.3 | 修复了 pytest 8.1+ 兼容性 |
| pytest-html | 4.1.1 | HTML 报告生成 |
| pytest-xdist | 3.6.1 | 并行测试支持 |

**经验教训**：
- 定期更新依赖版本，关注官方兼容性说明
- 使用 `pip check` 检查依赖冲突
- 在 `requirements.txt` 中明确指定版本号

---

### 2. 环境变量覆盖问题

**问题描述**：
- 在 `.env` 文件中定义了 `USERNAME` 配置项
- Windows 系统默认设置了 `USERNAME` 环境变量（如 "Admin"）
- 系统环境变量覆盖了自定义配置，导致登录用户名错误

**解决方案**：
- 将配置项命名改为业务相关前缀，避免与系统变量冲突

```ini
# 错误示例
USERNAME=w
PASSWORD=admin@#123

# 正确示例
TEST_USERNAME=w
TEST_PASSWORD=admin@#123
```

**经验教训**：
- 环境变量命名使用业务前缀（如 `TEST_`、`APP_`）
- 避免使用系统常见变量名（`USERNAME`、`PATH`、`HOME` 等）
- 在配置读取时添加默认值兜底

---

### 3. 窗口大小与坐标定位问题

**问题描述**：
- 录制脚本使用固定坐标点击（如 `canvas.click(position={"x":609,"y":469})`）
- 窗口未最大化时，坐标定位不准确
- `page.maximize()` 方法在部分 Playwright 版本中不存在

**解决方案**：
- 使用 `set_viewport_size` 设置固定窗口尺寸

```python
# 在 conftest.py 中配置
context = browser.new_context(viewport={"width": 1920, "height": 1080})
```

**经验教训**：
- 坐标定位必须配合固定窗口尺寸
- 优先使用元素选择器而非坐标定位
- 避免使用 `page.maximize()`，改用 `set_viewport_size`

---

### 4. 操作速度过快问题

**问题描述**：
- Playwright 操作速度过快，页面未加载完成就执行下一步
- 被目标网站识别为爬虫，导致接口报错
- 动态数据（如数字从1增长到3000）未稳定就进行断言

**解决方案**：
- 在 `.env` 中配置 `SLOW_MO=1000`（毫秒）
- 在关键操作前添加人类延迟

```python
def human_delay(self, min_ms: int = 500, max_ms: int = 1500):
    delay = random.uniform(min_ms / 1000, max_ms / 1000)
    time.sleep(delay)
```

**经验教训**：
- 设置合理的动作延迟，模拟人类操作速度
- 使用 `wait_for_load_state("networkidle")` 等待网络空闲
- 避免连续快速操作，适当添加随机延迟

---

### 5. 选择器语法错误问题

**问题描述**：
- 使用了错误的选择器语法，导致定位失败

**常见错误语法**：
| 错误语法 | 正确方式 | 说明 |
|----------|----------|------|
| `role=treeitem[name*='xxx']` | `page.get_by_role("treeitem", name="xxx")` | `role=` 不能与属性选择器组合 |
| `div:has-text('^重置$')` | `page.locator("div").filter(has_text=re.compile(r"^重置$"))` | `:has-text()` 不支持正则 |
| `text=xxx` | `page.get_by_text("xxx")` | `text=` 语法已废弃 |

**经验教训**：
- 优先使用 Playwright 官方推荐的 API（`get_by_role`、`get_by_text`、`get_by_placeholder`、`get_by_label`）
- 避免使用复杂的 CSS 选择器
- 使用 `filter(has_text=re.compile())` 实现正则匹配

---

### 6. 多元素匹配问题

**问题描述**：
- 选择器匹配到多个元素，Playwright 严格模式报错

```
strict mode violation: locator("div").filter(has_text="重置") resolved to 12 elements
```

**解决方案**：
- 使用 `.first` 选择第一个匹配元素
- 使用更精确的选择器

```python
# 正确方式
self.page.locator("div").filter(has_text="重置").first.click()
```

**经验教训**：
- 确保选择器唯一性，必要时使用 `.first`、`.last` 或索引
- 结合上下文定位（如父元素、兄弟元素）
- 避免过于宽泛的选择器（如单独使用 `div`）

---

### 7. 页面状态管理问题

**问题描述**：
- 重置搜索后页面状态未完全恢复
- 选择菜单后地区筛选未重置
- 测试用例之间状态互相影响

**解决方案**：
- 在 `reset_search` 方法中添加额外操作确保状态正确

```python
def reset_search(self):
    self.home_page.click_reset_button()
    self.home_page.click_button_by_name("全国")  # 恢复地区筛选
```

**经验教训**：
- 重置操作需要考虑完整的页面状态恢复
- 使用 session 级 fixture 共享登录状态
- 测试用例设计时考虑状态隔离

---

### 8. 动态加载与断言重试问题

**问题描述**：
- 页面元素已可点击，但断言目标元素还在加载中
- 数字从1增长到3000需要时间，直接断言会失败
- 列表有加载中状态，需要等待加载完成

**解决方案**：
- 创建重试断言工具类

```python
class RetryAssert:
    @staticmethod
    def expect_text(page, selector, text, max_retries=5, delay_ms=1000):
        from playwright.sync_api import expect
        for attempt in range(max_retries):
            try:
                expect(page.locator(selector)).to_contain_text(text)
                return
            except AssertionError as e:
                if attempt < max_retries - 1:
                    time.sleep(delay_ms / 1000)
                else:
                    raise e
```

**经验教训**：
- 对动态数据使用重试断言
- 添加等待加载状态消失的逻辑
- 避免硬编码等待时间，使用 Playwright 自动等待机制

---

### 9. 测试用例组织问题

**问题描述**：
- 录制脚本是连续动作，需要基于上一个动作的结果
- 拆分成独立测试用例会导致状态丢失
- 每个用例重新登录效率低下

**解决方案**：
- 使用 pytest session 级 fixture 共享状态

```python
@pytest.fixture(scope="session")
def logged_in_home_handle(page):
    handle = HomeHandle(page)
    handle.login()
    yield handle
```

**经验教训**：
- 连续业务流程使用共享状态
- 测试用例之间按顺序执行，继承前一个用例的状态
- 关键节点添加断言验证

---

## 三、框架设计最佳实践

### 1. 分层架构

```
ui_auto_project/
├── config/          # 配置层：环境变量、配置读取
├── base/            # 基础层：通用操作封装
├── pages/           # 页面层：页面元素定位和原子操作
├── handles/         # 业务层：跨页面业务流程
├── tests/           # 测试层：测试用例
└── utils/           # 工具层：日志、重试等
```

### 2. 元素定位优先级

| 优先级 | 方法 | 说明 |
|--------|------|------|
| 1 | `get_by_role()` | 语义化定位，最稳定 |
| 2 | `get_by_label()` | 表单元素首选 |
| 3 | `get_by_placeholder()` | 输入框定位 |
| 4 | `get_by_text()` | 文本内容定位 |
| 5 | `locator().filter()` | 复杂筛选 |
| 6 | CSS/XPath | 万不得已使用 |

### 3. 测试执行建议

- 使用 `--browser` 参数指定浏览器
- 添加 `--slowmo` 参数调试
- 生成 HTML 报告便于分析失败原因
- 使用 `--headed` 模式观察执行过程

---

## 四、总结

| 问题类别 | 核心解决方案 |
|----------|--------------|
| 环境配置 | 使用业务前缀命名环境变量 |
| 元素定位 | 优先使用 Playwright 官方 API |
| 操作稳定性 | 添加人类延迟，等待网络空闲 |
| 状态管理 | 使用 session fixture 共享状态 |
| 断言可靠性 | 使用重试断言处理动态数据 |
| 代码维护 | 遵循分层架构，方法职责单一 |

通过以上经验，可以有效避免常见的 UI 自动化框架建设问题，提高测试稳定性和可维护性。
