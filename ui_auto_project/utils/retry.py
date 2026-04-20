import time
import functools
from playwright._impl._errors import Error as PlaywrightError

def retry_assert(max_retries: int = 5, delay_ms: int = 1000):
    """
    重试装饰器 - 用于处理动态加载场景
    
    :param max_retries: 最大重试次数
    :param delay_ms: 重试间隔（毫秒）
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except (AssertionError, PlaywrightError) as e:
                    last_exception = e
                    if attempt < max_retries - 1:
                        time.sleep(delay_ms / 1000)
            
            raise last_exception
        
        return wrapper
    return decorator

class RetryAssert:
    """重试断言工具类"""
    
    @staticmethod
    def expect_text(page, selector: str, text: str, max_retries: int = 5, delay_ms: int = 1000):
        """
        重试断言文本内容（处理数字动态增长等场景）
        
        :param page: Playwright Page 对象
        :param selector: 元素选择器
        :param text: 期望文本
        :param max_retries: 最大重试次数（默认5次）
        :param delay_ms: 重试间隔（默认1000毫秒）
        """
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
    
    @staticmethod
    def expect_visible(page, selector: str, max_retries: int = 5, delay_ms: int = 1000):
        """
        重试断言元素可见
        
        :param page: Playwright Page 对象
        :param selector: 元素选择器
        :param max_retries: 最大重试次数
        :param delay_ms: 重试间隔（毫秒）
        """
        from playwright.sync_api import expect
        
        for attempt in range(max_retries):
            try:
                expect(page.locator(selector)).to_be_visible()
                return
            except AssertionError as e:
                if attempt < max_retries - 1:
                    time.sleep(delay_ms / 1000)
                else:
                    raise e
    
    @staticmethod
    def expect_value(page, selector: str, value: str, max_retries: int = 5, delay_ms: int = 1000):
        """
        重试断言输入框值
        
        :param page: Playwright Page 对象
        :param selector: 元素选择器
        :param value: 期望值
        :param max_retries: 最大重试次数
        :param delay_ms: 重试间隔（毫秒）
        """
        from playwright.sync_api import expect
        
        for attempt in range(max_retries):
            try:
                expect(page.locator(selector)).to_have_value(value)
                return
            except AssertionError as e:
                if attempt < max_retries - 1:
                    time.sleep(delay_ms / 1000)
                else:
                    raise e
