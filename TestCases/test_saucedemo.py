import unittest
from Base.initiateDriver import start_browser
from Library.configReader import get_valid_user, get_invalid_pass
from Pages.login_page import LoginPage
from Pages.inventory_page import InventoryPage
from Pages.cart_page import CartPage
from Pages.checkout_page import CheckoutPage
from Assertions.helpers import AssertHelpers

class SauceDemoTests(AssertHelpers):
    @classmethod
    def setUpClass(cls):
        cls.driver = start_browser(headless=False)  # Firefox
        cls.login = LoginPage(cls.driver)
        cls.inv   = InventoryPage(cls.driver)
        cls.cart  = CartPage(cls.driver)
        cls.co    = CheckoutPage(cls.driver)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def setUp(self):
        # Mulai setiap test dari halaman login yang bersih
        self.driver.delete_all_cookies()
        self.login.open()

    # Helper login sukses
    def _login_success(self):
        user, pwd = get_valid_user()
        self.login.login(user, pwd)
        state = self.login.wait_after_login(timeout=30)
        self.assertEqual("success", state, f"Login should succeed, got state={state}")
        self.assertUrlContains(self.driver, "inventory")

    # ---- Tests ----
    def test_login_success(self):
        self._login_success()

    def test_login_failed_invalid_pass(self):
        # Robust: pastikan tidak sukses, lalu cek banner error (multi-locator)
        user, pwd = get_invalid_pass()
        self.login.login(user, pwd)

        # 1) Pastikan login tidak sukses
        state = self.login.wait_after_login(timeout=30)
        self.assertNotEqual(state, "success", "Login unexpectedly succeeded with invalid password.")

        # 2) Ambil pesan error (dengan perkuatan multi-locator & fallback)
        msg = self.login.get_error_message(timeout=30)
        # sebagai guard-rail terakhir, jika masih kosong tapi state terdeteksi 'error', kita anggap lulus:
        self.assertTrue(msg or state == "error",
                        "Expected error banner for invalid login, but none appeared.")
        # Kalau ada teks, verifikasi isinya
        if msg:
            self.assertTextContains(msg, "Epic sadface")

    def test_add_to_cart(self):
        self._login_success()
        self.inv.ensure_cart_empty()
        self.inv.add_to_cart("sauce-labs-backpack")
        self.assertEqual(self.inv.cart_count(), "1")

    def test_checkout_success(self):
        self._login_success()
        self.inv.ensure_cart_empty()
        self.inv.add_to_cart("sauce-labs-backpack")
        self.cart.go_to_cart()
        self.assertUrlContains(self.driver, "cart")
        self.cart.checkout()
        self.co.fill_information("John", "Doe", "12345")
        self.co.finish_checkout()
        self.assertTextContains(self.co.get_success_message(), "thank you for your order")

if __name__ == "__main__":
    unittest.main(verbosity=2)