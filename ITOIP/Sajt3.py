from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import time

def load_ITOIP(url):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(url)
    return driver

def test_klik_na_QA():
    driver = load_ITOIP("https://itoip.rs/")
    time.sleep(4)

    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)
    time.sleep(3)

    driver.find_element(By.CSS_SELECTOR, '[data-title="Testiranje softvera (QA)"]').click()
    time.sleep(3)

    driver.find_element(By.XPATH,'/html/body/div[2]/main/div/section[1]/div[1]/div[2]/section/div[2]/div[1]/div/div[3]/p[2]/a').click()

    assert 'Testiranje softvera\n(QA) kurs' in driver.find_element(By.ID, 'qa-main-heading').text
    close_chrome(driver)

def close_chrome(driver):
    driver.minimize_window()
    driver.quit()