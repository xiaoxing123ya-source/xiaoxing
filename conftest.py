import pytest
from playwright.sync_api import sync_playwright
from pages.bing_home_page import BingHomePage

@pytest.fixture(scope="module")
def browser():
    """模块级夹具：启动一次Edge浏览器"""
    with sync_playwright() as p:
        browser = p.chromium.launch(
            channel="msedge",
            headless=False,  # 显示浏览器，便于调试
            slow_mo=100      # 放慢操作速度
        )
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()

@pytest.fixture(scope="function")
def bing_home(browser):
    """函数级夹具：初始化必应首页"""
    home_page = BingHomePage(browser)
    home_page.open()
    yield home_page