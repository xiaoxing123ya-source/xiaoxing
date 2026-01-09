import pytest
from pages.bing_result_page import BingResultPage
basic_search_data = [
    ("测试", "测试"),
    ('Flask','Flask'),
    ('海棠','海棠')
]
# 使用pytest的参数化装饰器，将测试数据传递给测试函数
@pytest.mark.parametrize("input_keyword, expected_keyword", basic_search_data)
def test_bing_basic_search(bing_home, input_keyword, expected_keyword):
    # 定义测试函数，函数名以test_开头是pytest识别测试用例的规则
    # bing_home：是pytest的fixture（夹具），会自动初始化必应首页的页面对象
    bing_home.input_search_keyword(input_keyword)
    bing_home.submit_search()

    # 手动创建结果页对象（无导入依赖）
    result_page = BingResultPage(bing_home.page)

    # 调试日志
    print(f"\n===== 调试信息 =====")
    print(f"输入关键字：{input_keyword}")
    print(f"搜索框返回关键字：{result_page.get_search_keyword()}")
    print(f"第一个结果标题：{result_page.get_first_result_title()}")
    print(f"====================\n")

    # 校验
    assert result_page.is_result_contains_keyword(expected_keyword), \
        f"结果标题不含关键字：{result_page.get_first_result_title()}"