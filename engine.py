import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class AutomationEngine:

    def __init__(self):

        options = Options()

        # prevent detection
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option(
            "excludeSwitches", ["enable-automation"]
        )
        options.add_experimental_option(
            "useAutomationExtension", False
        )

        # ✅ ADD THIS LINE
        options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        # remove webdriver flag
        self.driver.execute_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )

        self.wait = WebDriverWait(self.driver, 120)
    def load_credentials(self, app):

        with open("vault/credentials.json") as f:
            return json.load(f)[app]


    def load_flow(self, app):

        with open(f"flows/{app}.json") as f:
            return json.load(f)


    def find_elements(self, locator):

        locator_type = locator["type"]
        locator_value = locator["value"]

        by_map = {
            "id": By.ID,
            "xpath": By.XPATH,
            "name": By.NAME,
            "css": By.CSS_SELECTOR,
            "class": By.CLASS_NAME
        }

        # support fallback locators (list)
        if isinstance(locator_value, list):

            for value in locator_value:
                try:
                    self.wait.until(
                        EC.presence_of_element_located(
                            (by_map[locator_type], value)
                        )
                    )

                    elements = self.driver.find_elements(
                        by_map[locator_type], value
                    )

                    if elements:
                        return elements

                except:
                    pass

            raise Exception("Elements not found")

        else:

            self.wait.until(
                EC.presence_of_element_located(
                    (by_map[locator_type], locator_value)
                )
            )

            return self.driver.find_elements(
                by_map[locator_type], locator_value
            )


    def click(self, locator):
        element = self.find_elements(locator)
        self.wait.until(lambda d: element[0].is_enabled() and element[0].is_displayed())
        element[0].click()


    def enter_text(self, locator, text):

        elements = self.find_elements(locator)

        print(len(elements))
        if len(elements) > 1 and len(elements) == len(text):
            elements[0].click()
            for element, char in zip(elements, text):
                element.click()
                element.send_keys(char)

        # single input
        else:
            print("hi")
            elements[0].click()
            elements[0].send_keys(text)


    def run(self, app, otp):

        flow = self.load_flow(app)
        creds = self.load_credentials(app)

        self.driver.get(flow["url"])

        for step in flow["steps"]:

            action = step["action"]

            if action == "enter_text":

                value = step["value"] \
                    .replace("{email}", creds["email"]) \
                    .replace("{password}", creds["password"]) \
                    .replace("{otp}", otp)
                
                self.enter_text(step["locator"], value)

            elif action == "click":

                self.click(step["locator"])
            

        print("Automation complete")