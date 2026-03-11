from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

from engine import AutomationEngine
import os
import time

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver, 20)

download_path = r"C:\Users\satmak421\Downloads"

driver.get("http://10.0.0.101:5800")

time.sleep(5)  # wait for UI to load

wait.until(
    EC.element_to_be_clickable(
        (By.ID, "screenshot")
    )
).click()

print("Clicked SVG at index 3")

def wait_for_download(folder, timeout=100):
    start_time = time.time()
    time.sleep(100)
    
def get_latest_file(folder):
    files = [os.path.join(folder, f) for f in os.listdir(folder)]
    files = [f for f in files if os.path.isfile(f)]
    latest_file = max(files, key=os.path.getctime)
    return latest_file

def open_latest_download(folder):
    wait_for_download(folder)
    latest_file = get_latest_file(folder)
    print("Opening:", latest_file)
    os.startfile(latest_file)

open_latest_download(download_path)



otp = "25415733"   # later from STB screenshot

engine = AutomationEngine()

engine.run("disney", otp)
