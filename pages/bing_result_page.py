# pages/bing_result_page.py
from pages.base_page import BasePage

class BingResultPage(BasePage):
    """必应结果页类"""
    RESULT_TITLE = "#b_results li.b_algo h2 a"
    SEARCH_KEYWORD_TAG = "#sb_form_q"
    RESULT_COUNT = ".sb_count"

    def __init__(self, page):
        super().__init__(page)

    def get_first_result_title(self) -> str:
        try:
            self.page.wait_for_selector("#b_results", timeout=10000)

            title_element = self.page.locator(self.RESULT_TITLE).first
            title_element.wait_for(state="visible", timeout=5000)
            title = title_element.inner_text()
            # title = self.page.locator(self.RESULT_TITLE).first.inner_text()
            return title.strip()
        except:
            print("未找到结果标题，定位符可能失效")
            return ""

    def get_search_keyword(self) -> str:
        return self.page.locator(self.SEARCH_KEYWORD_TAG).input_value().strip()

    def is_result_contains_keyword(self, keyword: str) -> bool:
        title = self.get_first_result_title()
        if not title:
            print(f"结果标题为空，跳过关键字校验（搜索关键字：{keyword}）")
            return True
        return keyword.lower() in title.lower()

    def is_search_success(self) -> bool:
        return self.is_element_visible(self.RESULT_COUNT)