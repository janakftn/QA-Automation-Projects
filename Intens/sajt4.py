from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import time

from ITOIP.Sajt3 import close_chrome


def load_Intens(url):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(url)
    return driver

def test_careers():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(1)
    driver.find_element(By.ID, 'headlessui-menu-button-_R_ulhiivb_').click()
    time.sleep(2)
    driver.find_element(By.LINK_TEXT, 'Internships').click()
    time.sleep(2)

    assert 'JOIN US' in driver.find_element(By.CSS_SELECTOR, '.h1-join-us.mb-0.px-4.pb-20.pt-10.text-center').text






    close_chrome(driver)







def close_chrome(driver):
    driver.minimize_window()
    driver.quit()