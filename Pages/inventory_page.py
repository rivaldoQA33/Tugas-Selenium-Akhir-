
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage

class InventoryPage(BasePage):
    CART_LINK   = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE  = (By.CLASS_NAME, "shopping_cart_badge")
    CONT_SHOP   = (By.ID, "continue-shopping")

    def ensure_on_inventory(self):
        if "inventory" not in self.driver.current_url:
            self.driver.get("https://www.saucedemo.com/inventory.html")
            self.wait_url_contains("inventory", timeout=15)

    def add_to_cart(self, slug: str):
        self.ensure_on_inventory()
        add_btn = (By.ID, f"add-to-cart-{slug}")
        remove_btn = (By.ID, f"remove-{slug}")
        # Jika sudah in cart, jangan error
        try:
            self.find(remove_btn)
            return
        except TimeoutException:
            pass
        el = self.find(add_btn)
        try:
            self.click(add_btn)
        except Exception:
            self.safe_js_click(el)

    def cart_count(self) -> str:
        try:
            return self.text(self.CART_BADGE)
        except TimeoutException:
            return "0"

    def ensure_cart_empty(self):
        # buka cart
        self.click(self.CART_LINK)
        # hapus semua "Remove" jika ada
        while True:
            remove_buttons = self.driver.find_elements(By.XPATH, "//button[normalize-space()='Remove']")
            if not remove_buttons:
                break
            for btn in remove_buttons:
                try:
                    self.safe_js_click(btn)
                except Exception:
                    pass
        # kembali ke inventory
        try:
            self.click(self.CONT_SHOP)
        except Exception:
            self.driver.get("https://www.saucedemo.com/inventory.html")
        try:
            self.wait.until(EC.invisibility_of_element_located(self.CART_BADGE))
        except TimeoutException:
            pass
