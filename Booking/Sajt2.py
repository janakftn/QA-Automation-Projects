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
    assert 'Find your next stay' in driver.find_element(By.XPATH, "//span[text()='Find your next stay']").text

def test_input_latinica():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)
    driver.find_element(By.ID, "searchbox-horizontal-destination-input").send_keys("Beograd")
    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").send_keys(Keys.ENTER)

    assert "Pretražite hotele u Beogradu" in driver.find_element(By.TAG_NAME, "h1").text
    time.sleep(3)

def test_input_cirilica():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)
    driver.find_element(By.ID, "searchbox-horizontal-destination-input").send_keys("Београд")
    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").send_keys(Keys.ENTER)

    assert "Pretražite hotele u Beogradu" in driver.find_element(By.TAG_NAME, "h1").text
    time.sleep(3)


def test_prazna_pretraga():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)
    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").click()

    time.sleep(3)

    assert 'Unesite destinaciju da biste počeli pretragu.' in driver.find_element(By.CLASS_NAME, "df445009d0").text

def test_input_dve_reci():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)
    driver.find_element(By.ID, "searchbox-horizontal-destination-input").send_keys("Novi Sad")
    time.sleep(3)

    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").send_keys(Keys.ENTER)

    time.sleep(5)

    assert "Novi Sad" in driver.find_element(By.TAG_NAME, "h1").text

def test_celokupna_pretraga():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)

    #Destinacija
    driver.find_element(By.ID, "searchbox-horizontal-destination-input").send_keys("Beograd")
    time.sleep(3)

    #Datumi
    driver.find_element(By.CSS_SELECTOR, '[data-testid="date-display-field-start"]').click()
    time.sleep(5)

    driver.find_element(By.CSS_SELECTOR, '[data-date="2026-12-21"]').click()
    driver.find_element(By.CSS_SELECTOR, '[data-date="2026-12-26"]').click()

    #Broj gostiju
    driver.find_element(By.CSS_SELECTOR, '[data-testid="occupancy-config"]').click()
    driver.find_element(By.CSS_SELECTOR, '.de576f5064.b46cd7aad7.e26a59bb37.c295306d66.c7a901b0e7.aaf9b6e287.dc8366caa6.e7f2b1a356').click()
    time.sleep(5)

    #Pretraga
    time.sleep(5)
    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").send_keys(Keys.ENTER)

    assert driver.find_element(By.XPATH, "//span[text()='3 odrasla · 0 dece · 1 jedinica']").text
    assert "Beograd" in driver.find_element(By.TAG_NAME, "h1").text

def test_celokupna_pretraga_i_izmena():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)

    #Destinacija
    driver.find_element(By.ID, "searchbox-horizontal-destination-input").send_keys("Beograd")
    time.sleep(2)

    #Datumi
    driver.find_element(By.CSS_SELECTOR, '[data-testid="date-display-field-start"]').click()
    time.sleep(2)

    driver.find_element(By.CSS_SELECTOR, '[data-date="2026-12-21"]').click()
    driver.find_element(By.CSS_SELECTOR, '[data-date="2026-12-26"]').click()

    #Broj gostiju
    driver.find_element(By.CSS_SELECTOR, '[data-testid="occupancy-config"]').click()
    driver.find_element(By.CSS_SELECTOR, '.de576f5064.b46cd7aad7.e26a59bb37.c295306d66.c7a901b0e7.aaf9b6e287.dc8366caa6.e7f2b1a356').click()
    time.sleep(2)

    #Pretraga
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").send_keys(Keys.ENTER)

    #Broj gostiju
    driver.find_element(By.CSS_SELECTOR, '[data-testid="occupancy-config"]').click()
    driver.find_element(By.CSS_SELECTOR, '.de576f5064.b46cd7aad7.e26a59bb37.c295306d66.c7a901b0e7.aaf9b6e287.c857f39cb2.e7f2b1a356').click()
    time.sleep(2)
    driver.find_element(By.CLASS_NAME, "bc7af14f80").click()
    time.sleep(2)

    #Pretraga
    driver.find_element(By.CSS_SELECTOR, '.de576f5064.b46cd7aad7.d0a01e3d83.c7a901b0e7.f3e59d528f.bbf83acb81.ac578c789a.a9d40b8d51').send_keys(Keys.ENTER)
    time.sleep(5)

    assert driver.find_element(By.XPATH, "//span[text()='2 odrasla · 0 dece · 1 jedinica']").text



def close_chrome(driver):
    driver.minimize_window()
    driver.quit()