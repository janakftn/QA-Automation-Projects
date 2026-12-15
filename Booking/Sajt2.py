from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import time

def load_booking(url):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(url)
    return driver


def test_promena_jezika():
    driver=load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, '[data-testid="header-language-picker-trigger"]').click()
    time.sleep(2)
    driver.find_element(By.XPATH, "//span[text()='English (UK)']/..").click()
    time.sleep(3)







def close_chrome(driver):
    driver.minimize_window()
    driver.quit()