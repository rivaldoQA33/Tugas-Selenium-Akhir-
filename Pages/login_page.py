import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from .base_page import BasePage

class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    BTN_LOGIN = (By.ID, "login-button")

    # locator utama yang biasanya muncul
    ERROR    = (By.CSS_SELECTOR, "[data-test='error']")

    # beberapa alternatif locator (jaga-jaga tampilan beda/terlambat)
    ERROR_CANDIDATES = [
        (By.CSS_SELECTOR, "[data-test='error']"),
        (By.CSS_SELECTOR, ".error-message-container"),           # container
        (By.XPATH, "//h3[contains(., 'Epic sadface')]"),         # judul msg
        (By.XPATH, "//*[contains(@class,'error') and contains(.,'Epic sadface')]"),
    ]

    def open(self):
        self.driver.get(self.URL)
        # Pastikan DOM siap & field terlihat
        self.wait_dom_ready(timeout=15)
        self.wait_visible(self.USERNAME, timeout=15)
        self.wait_visible(self.PASSWORD, timeout=15)

    def _js_submit_login(self):
        # Submit via JS sebagai fallback terakhir
        try:
            self.driver.execute_script(
                "var b=document.querySelector('#login-button');"
                "if(b){b.click();}"
                "var f=document.querySelector('form');"
                "if(f){f.submit();}"
            )
        except Exception:
            pass

    def login(self, username: str, password: str):
        # Ketik dengan jeda kecil agar stabil
        self.type(self.USERNAME, username)
        self.small_sleep(0.25)
        self.type(self.PASSWORD, password)
        self.small_sleep(0.25)

        # Coba beberapa cara submit: click → ENTER → JS submit (3 siklus)
        for _ in range(3):
            try:
                self.click(self.BTN_LOGIN)
            except Exception:
                pass
            time.sleep(0.5)
            if "inventory" in self.driver.current_url:
                return

            try:
                self.find(self.PASSWORD).send_keys(Keys.RETURN)
            except Exception:
                pass
            time.sleep(0.5)
            if "inventory" in self.driver.current_url:
                return

            self._js_submit_login()
            time.sleep(0.5)
            if "inventory" in self.driver.current_url:
                return

            # jika banner error sudah terlihat, stop
            try:
                el = self.driver.find_element(*self.ERROR)
                if el.is_displayed():
                    return
            except NoSuchElementException:
                pass

    def wait_after_login(self, timeout=30):
        """
        polling:
        - 'success' jika URL mengandung 'inventory'
        - 'error'   jika banner error terlihat
        - 'unknown' jika keduanya tidak terjadi hingga timeout
        """
        end = time.time() + timeout
        while time.time() < end:
            if "inventory" in self.driver.current_url:
                return "success"
            # cek salah satu candidate error terlihat
            for loc in self.ERROR_CANDIDATES:
                try:
                    el = self.driver.find_element(*loc)
                    if el.is_displayed():
                        return "error"
                except NoSuchElementException:
                    continue
            time.sleep(0.1)
        return "unknown"

    def get_error_message(self, timeout=30) -> str:
        """
        Tunggu banner error muncul (multi-locator). Jika tetap tidak ketemu,
        fallback cek 'Epic sadface' di page_source.
        """
        # coba tunggu tiap kandidat bergiliran (tiap kandidat 1/3 dari total waktu)
        per_loc_timeout = max(3, timeout // max(1, len(self.ERROR_CANDIDATES)))
        for loc in self.ERROR_CANDIDATES:
            try:
                el = self.wait_visible(loc, timeout=per_loc_timeout)
                try:
                    self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
                except Exception:
                    pass
                txt = el.text.strip()
                if txt:
                    return txt
            except TimeoutException:
                continue

        # Fallback terakhir: cari “Epic sadface” di source
        try:
            if "Epic sadface" in self.driver.page_source:
                return "Epic sadface"
        except Exception:
            pass
        return ""