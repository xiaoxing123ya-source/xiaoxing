from playwright.sync_api import Page
import time
class BasePage:
    def __init__(self, page: Page):
        self.page = page
        # self.page.set_viewport_size({"width": 1920, "height": 1080})
    def navigate(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator: str):
        self.page.locator(locator).scroll_into_view_if_needed()
        self.page.click(locator, force=True)

    def fill(self, locator: str, text: str):
        self.page.locator(locator).scroll_into_view_if_needed()
        self.page.fill(locator, text, force=True)

    def wait_for_load(self):
        self.page.wait_for_load_state("networkidle")
        # time.sleep(0.2)  # 从1s缩短为0.2s（网络空闲后无需久等）

    def wait_for_element(self, locator: str, timeout: int = 10000):
        self.page.wait_for_selector(locator, state="visible", timeout=timeout)

    def is_element_visible(self, locator: str) -> bool:
        try:
            self.wait_for_element(locator, timeout=3000)
            return self.page.locator(locator).is_visible()
        except:
            return False

    def get_element_text(self, locator: str) -> str:
        try:
            return self.page.locator(locator).inner_text()
        except:
            return ""