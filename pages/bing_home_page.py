from pages.base_page import BasePage
import time

class BingHomePage(BasePage):
    """必应首页类：仅处理首页操作，不导入结果页"""
    SEARCH_INPUT = "#sb_form_q"  # 必应搜索输入框

    def __init__(self, page):
        super().__init__(page)
        self.url = "https://cn.bing.com/"

    def open(self):
        """打开必应首页"""
        self.navigate(self.url)
        # self.wait_for_load()
        self.wait_for_element(self.SEARCH_INPUT)

    def input_search_keyword(self, keyword: str):
        """在搜索框输入关键字"""
        self.click(self.SEARCH_INPUT)  # 激活搜索框
        self.fill(self.SEARCH_INPUT, keyword)  # 输入关键字
        time.sleep(0.5)

    def submit_search(self):
        """提交搜索（按回车键）"""
        self.page.focus(self.SEARCH_INPUT)
        self.page.keyboard.press("Enter")
        self.wait_for_load()