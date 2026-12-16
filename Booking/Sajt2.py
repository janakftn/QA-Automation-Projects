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
    close_chrome(driver)


def test_input_latinica():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)
    driver.find_element(By.ID, "searchbox-horizontal-destination-input").send_keys("Beograd")
    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").send_keys(Keys.ENTER)

    assert "Pretražite hotele u Beogradu" in driver.find_element(By.TAG_NAME, "h1").text
    time.sleep(3)
    close_chrome(driver)


def test_input_cirilica():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)
    driver.find_element(By.ID, "searchbox-horizontal-destination-input").send_keys("Београд")
    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").send_keys(Keys.ENTER)

    assert "Pretražite hotele u Beogradu" in driver.find_element(By.TAG_NAME, "h1").text
    time.sleep(3)
    close_chrome(driver)


def test_prazna_pretraga():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)
    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").click()

    time.sleep(3)

    assert 'Unesite destinaciju da biste počeli pretragu.' in driver.find_element(By.CLASS_NAME, "df445009d0").text
    close_chrome(driver)


def test_input_dve_reci():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)
    driver.find_element(By.ID, "searchbox-horizontal-destination-input").send_keys("Novi Sad")
    time.sleep(3)

    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").send_keys(Keys.ENTER)

    time.sleep(5)

    assert "Novi Sad" in driver.find_element(By.TAG_NAME, "h1").text
    close_chrome(driver)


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
    close_chrome(driver)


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
    close_chrome(driver)


def test_filteri():
    driver = load_booking('https://www.booking.com/searchresults.sr.html?ss=beograd&checkin=2026-12-21&checkout=2026-12-26&group_adults=3&no_rooms=1&group_children=0')

    time.sleep(7)

    #hotel
    driver.find_element(By.XPATH,"//div[@data-testid='filters-group-label-content' and text()='Hoteli']/ancestor::label").click()
    time.sleep(2)

    #apartman
    driver.find_element(By.XPATH,"//div[@data-testid='filters-group-label-content' and text()='Apartmani']/ancestor::label").click()
    time.sleep(3)

    assert driver.find_element(By.CSS_SELECTOR, '[data-testid="filter-group:filter-group-ht_id"] div[aria-label="Primenjeno je 2 filtera"]').is_displayed()
    close_chrome(driver)


def test_sortiranje_po_najnizoj_ceni():
    driver = load_booking('https://www.booking.com/searchresults.sr.html?ss=beograd&checkin=2026-12-21&checkout=2026-12-26&group_adults=3&no_rooms=1&group_children=0')
    time.sleep(5)

    # Otvaranje sortiranja
    driver.find_element(By.CSS_SELECTOR, '[data-testid="sorters-left-panel-toggle"]').click()
    time.sleep(2)

    # Sortiranje po najnižoj ceni
    driver.find_element(By.CSS_SELECTOR, 'input[data-id="price"]').click()
    time.sleep(3)

    assert driver.find_element(By.CSS_SELECTOR, 'input[data-id="price"]').is_selected()
    close_chrome(driver)


def test_promena_broja_soba():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')

    time.sleep(5)

    # Otvaranje broja gostiju i soba
    driver.find_element(By.CSS_SELECTOR, '[data-testid="occupancy-config"]').click()
    time.sleep(2)

    # Povećanje broja soba na 2
    driver.find_element(By.XPATH, "//input[@id='no_rooms']/following-sibling::button[2]").click()
    time.sleep(1)

    # Unos destinacije
    driver.find_element(By.ID, "searchbox-horizontal-destination-input").send_keys("Beograd")
    time.sleep(2)

    driver.find_element(By.CSS_SELECTOR, ".de576f5064.b46cd7aad7.ced67027e5.dda427e6b5.f3e59d528f.ca8e0b9533.aff43c6ce5.a9d40b8d51").send_keys(Keys.ENTER)
    time.sleep(2)

    assert "2 jedinice" in driver.find_element(By.CSS_SELECTOR, '[data-testid="occupancy-config"]').text
    close_chrome(driver)


def test_uklanjanje_filtera():
    driver = load_booking('https://www.booking.com/searchresults.sr.html?ss=beograd&checkin=2026-12-21&checkout=2026-12-26&group_adults=3&no_rooms=1&group_children=0')

    time.sleep(7)

    # hotel
    driver.find_element(By.XPATH,"//div[@data-testid='filters-group-label-content' and text()='Hoteli']/ancestor::label").click()
    time.sleep(2)

    # apartman
    driver.find_element(By.XPATH,"//div[@data-testid='filters-group-label-content' and text()='Apartmani']/ancestor::label").click()
    time.sleep(3)

    driver.find_element(By.XPATH,"//div[@data-testid='filters-group-label-content' and text()='Hoteli']/ancestor::label").click()
    time.sleep(2)

    assert driver.find_element(By.CSS_SELECTOR,'button[data-testid="filter:ht_id=201"][aria-label="Uklonite filter Apartmani"]').is_displayed()
    close_chrome(driver)


def test_otvaranje_detalja_smestaja():
    driver = load_booking('https://www.booking.com/searchresults.sr.html?ss=beograd&checkin=2026-12-21&checkout=2026-12-26&group_adults=3&no_rooms=1&group_children=0')

    time.sleep(7)

    driver.find_element(By.CSS_SELECTOR, '[data-testid="property-card"] a[data-testid="title-link"]').click()
    time.sleep(5)

    assert len(driver.window_handles) > 1
    close_chrome(driver)


def test_otvaranje_mape():
    driver = load_booking('https://www.booking.com/searchresults.sr.html?ss=beograd&checkin=2026-12-21&checkout=2026-12-26&group_adults=3&no_rooms=1&group_children=0')

    time.sleep(7)

    driver.find_element(By.XPATH, "//*[contains(text(), 'Prikaži na mapi')]").click()
    time.sleep(3)

    assert "map" in driver.current_url.lower() or len(driver.window_handles) > 1
    close_chrome(driver)


def test_meni():
    driver = load_booking('https://www.booking.com/searchresults.sr.html?ss=beograd&checkin=2026-12-21&checkout=2026-12-26&group_adults=3&no_rooms=1&group_children=0')
    time.sleep(5)

    driver.find_element(By.ID, 'flights').click()
    time.sleep(2)

    driver.find_element(By.CSS_SELECTOR, 'button[data-ui-name="input_location_to_segment_0"]').click()
    time.sleep(1)

    driver.find_element(By.XPATH, "//button[.//div[text()='Bilo gde']]").click()
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, 'button[data-ui-name="button_search_submit"]').click()

    time.sleep(2)

    assert "flights" in driver.current_url
    close_chrome(driver)


def test_promena_valute():
    driver = load_booking('https://www.booking.com/index.sr.html?aid=304142&label=mkt123sc-aa8bebe8-b9d0-4bda-b072-99accfab8497')
    time.sleep(5)

    driver.find_element(By.CSS_SELECTOR, '[data-testid="header-currency-picker-trigger"]').click()
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, '[data-testid="selection-item"]').click()
    time.sleep(3)

    assert "USD" in driver.find_element(By.CSS_SELECTOR, '[data-testid="header-currency-picker-trigger"]').text

    close_chrome(driver)

def close_chrome(driver):
    driver.minimize_window()
    driver.quit()