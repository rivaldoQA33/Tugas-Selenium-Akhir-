
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage

class CartPage(BasePage):
    CART_LINK   = (By.CLASS_NAME, "shopping_cart_link")
    CHECKOUT    = (By.ID, "checkout")
    CART_CONT   = (By.ID, "cart_contents_container")

    def go_to_cart(self):
        # Klik ikon cart
        self.click(self.CART_LINK)

        # Tunggu URL pindah ke cart; fallback paksa
        try:
            self.wait_url_contains("cart", timeout=15)
        except Exception:
            self.driver.get("https://www.saucedemo.com/cart.html")

        # Pastikan konten cart atau tombol checkout terlihat
        try:
            self.wait_visible(self.CART_CONT, timeout=15)
        except TimeoutException:
            self.wait_clickable(self.CHECKOUT, timeout=15)

    def checkout(self):
        # Pastikan tombol checkout clickable (fallback: buka cart lagi)
        try:
            self.wait_clickable(self.CHECKOUT, timeout=15)
        except TimeoutException:
            self.go_to_cart()
        self.click(self.CHECKOUT)
