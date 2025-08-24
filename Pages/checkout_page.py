
from selenium.webdriver.common.by import By
from .base_page import BasePage

class CheckoutPage(BasePage):
    FIRST = (By.ID, "first-name")
    LAST  = (By.ID, "last-name")
    ZIP   = (By.ID, "postal-code")
    CONT  = (By.ID, "continue")
    FINISH= (By.ID, "finish")
    DONE  = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def fill_information(self, first, last, zip_code):
        self.type(self.FIRST, first)
        self.type(self.LAST, last)
        self.type(self.ZIP, zip_code)
        self.click(self.CONT)

    def finish_checkout(self):
        self.click(self.FINISH)

    def get_success_message(self) -> str:
        return self.text(self.DONE).strip()
