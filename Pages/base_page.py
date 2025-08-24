
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException

class BasePage:
    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # --- waits & actions ---
    def wait_visible(self, locator, timeout=None):
        w = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return w.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator, timeout=None):
        w = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        return w.until(EC.element_to_be_clickable(locator))

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def safe_js_click(self, el):
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        self.driver.execute_script("arguments[0].click();", el)

    def click(self, locator):
        el = self.find(locator)
        try:
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
            self.wait_clickable(locator, timeout=10)
            el.click()
        except (ElementClickInterceptedException, TimeoutException, Exception):
            self.safe_js_click(el)

    def type(self, locator, text):
        el = self.wait_visible(locator)
        el.clear()
        el.send_keys(text)

    def text(self, locator):
        return self.wait_visible(locator).text

    def wait_url_contains(self, part, timeout=20):
        WebDriverWait(self.driver, timeout).until(EC.url_contains(part))

    def small_sleep(self, secs=0.2):
        time.sleep(secs)

    # --- page readiness helpers ---
    def wait_dom_ready(self, timeout=15):
        end = time.time() + timeout
        while time.time() < end:
            try:
                state = self.driver.execute_script("return document.readyState")
                if state == "complete":
                    return True
            except Exception:
                pass
            time.sleep(0.1)
        return False
