from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import time

def load_zara(url):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(url)
    return driver


def test_search_latinica():
    driver=load_zara('https://www.zara.com/rs/')

    driver.find_element(By.LINK_TEXT, 'PRETRAŽI').click()
    time.sleep(2)
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys('jakna')
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys(Keys.ENTER)
    time.sleep(2)
    assert "searchTerm=jakna&section=WOMAN" in driver.current_url
    close_chrome(driver)


def test_search_cirilica():
    driver=load_zara('https://www.zara.com/rs/')

    driver.find_element(By.LINK_TEXT, 'PRETRAŽI').click()
    time.sleep(2)
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys('јакна')
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys(Keys.ENTER)
    time.sleep(2)
    assert "searchTerm=%D1%98%D0%B0%D0%BA%D0%BD%D0%B0&section=WOMAN"  in driver.current_url
   # assert "searchTerm=јакна&section=WOMAN" in driver.current_url
    close_chrome(driver)

def test_click_padajuci_i_slika():
    driver=load_zara('https://www.zara.com/rs/')

    driver.find_element(By.CSS_SELECTOR, '.layout-open-menu-base.layout-desktop-open-menu.layout-catalog-desktop-menu__open-menu').click()
    time.sleep(5)
    driver.find_element(By.LINK_TEXT, "BESTSELLERS").click()
    time.sleep(5)
    driver.find_element(By.CSS_SELECTOR, ".media-image__image.media__wrapper--media").click()
    time.sleep(3)
    assert 'PARFEMSKA VODA' in driver.find_element(By.CLASS_NAME, "product-detail-perfume-info-panel__subtitle").text, 'Nije na dobroj stranici'
    close_chrome(driver)

def test_filter():
    driver=load_zara('https://www.zara.com/rs/')
    driver.find_element(By.CSS_SELECTOR,'.layout-open-menu-base.layout-desktop-open-menu.layout-catalog-desktop-menu__open-menu').click()
    time.sleep(5)
    driver.find_element(By.LINK_TEXT, "BESTSELLERS").click()
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, '.zds-layout-desktop__left-knee.products-category-view__left-knee-content').click()
    time.sleep(3)
    driver.find_element(By.XPATH, "//span[text()='XS']/..").click()
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, '[data-qa-action="filters-close"]').click()
    time.sleep(3)
    assert driver.find_element(By.CLASS_NAME, 'filters-button__count').text == '1'
    time.sleep(1)
    close_chrome(driver)

def test_filter_delete():
    driver=load_zara('https://www.zara.com/rs/')
    driver.find_element(By.CSS_SELECTOR,'.layout-open-menu-base.layout-desktop-open-menu.layout-catalog-desktop-menu__open-menu').click()
    time.sleep(5)
    driver.find_element(By.LINK_TEXT, "BESTSELLERS").click()
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, '[data-qa-action="filters-button"]').click()
    time.sleep(3)
    driver.find_element(By.XPATH, "//span[text()='XS']/..").click()
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, '[data-qa-action="filters-close"]').click()
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR,'[data-qa-action="filters-button"]').click()
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, '[data-qa-action="filters-clear-footer"]').click()
    assert len(driver.find_elements(By.CLASS_NAME, 'filters-button__count')) == 0
    close_chrome(driver)

def test_sortiranje():
    driver=load_zara('https://www.zara.com/rs/')
    driver.find_element(By.CSS_SELECTOR,'.layout-open-menu-base.layout-desktop-open-menu.layout-catalog-desktop-menu__open-menu').click()
    time.sleep(5)
    driver.find_element(By.LINK_TEXT, "BESTSELLERS").click()
    time.sleep(5)
    driver.find_element(By.CSS_SELECTOR, '[data-qa-action="filters-button"]').click()
    time.sleep(5)
    driver.find_element(By.CSS_SELECTOR, '.zds-checkbox.filters-group-layout-item.filters-group-text__item').click()


    time.sleep(3)
    driver.find_element(By.XPATH, "//span[text()='XS']/..").click()
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, '[data-qa-action="filters-close"]').click()
    time.sleep(3)
    assert driver.find_element(By.CLASS_NAME, 'filters-button__count').text == '2'
    close_chrome(driver)



def test_men():
    driver=load_zara('https://www.zara.com/rs/')
    driver.find_element(By.CSS_SELECTOR,'.layout-open-menu-base.layout-desktop-open-menu.layout-catalog-desktop-menu__open-menu').click()
    time.sleep(4)
    driver.find_element(By.LINK_TEXT, "MUŠKARCI").click()
    time.sleep(3)
    driver.find_element(By.LINK_TEXT, "AARON LEVINE X ZARA").click()
    assert "man-aaron-levine-editorial-l20637.html?v1=2824468" in driver.current_url
    close_chrome(driver)

def test_men_to_help():
    driver = load_zara('https://www.zara.com/rs/')
    driver.find_element(By.CSS_SELECTOR,'.layout-open-menu-base.layout-desktop-open-menu.layout-catalog-desktop-menu__open-menu').click()
    time.sleep(4)
    driver.find_element(By.LINK_TEXT, "MUŠKARCI").click()
    time.sleep(3)
    driver.find_element(By.LINK_TEXT, "AARON LEVINE X ZARA").click()
    time.sleep(3)
    driver.find_element(By.LINK_TEXT, 'POMOĆ').click()
    time.sleep(3)
    assert 'UPRAVLJANJE PROFILOM' in driver.find_elements(By.CSS_SELECTOR, '[data-qa-id="article-link"]')[1].text, 'Neuspesno'
    time.sleep(2)
    close_chrome(driver)

def test_men_to_gift_card():
    driver = load_zara('https://www.zara.com/rs/')
    driver.find_element(By.CSS_SELECTOR,'.layout-open-menu-base.layout-desktop-open-menu.layout-catalog-desktop-menu__open-menu').click()
    time.sleep(3)
    driver.find_element(By.LINK_TEXT, "MUŠKARCI").click()
    time.sleep(3)
    driver.find_element(By.LINK_TEXT, "AARON LEVINE X ZARA").click()
    time.sleep(3)
    driver.find_element(By.LINK_TEXT, 'POMOĆ').click()
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, '[data-qa-id="layout-desktop-open-menu-trigger"]').click()
    time.sleep(3)
    driver.find_element(By.LINK_TEXT,'POKLON KARTICA').click()
    time.sleep(2)
    close_chrome(driver)

def test_help_return():
    driver = load_zara('https://www.zara.com/rs/')

    driver.find_element(By.CSS_SELECTOR, '.layout-open-menu-base.layout-desktop-open-menu.layout-catalog-desktop-menu__open-menu').click()
    time.sleep(4)
    driver.find_element(By.LINK_TEXT, 'POMOĆ').click()
    time.sleep(3)

    driver.find_element(By.CSS_SELECTOR, 'a[data-qa-id="article-link"][href*="HowToReturn"]').click()
    time.sleep(3)

    assert 'HowToReturn' in driver.current_url
    close_chrome(driver)

def test_detail():
    driver = load_zara('https://www.zara.com/rs/')

    driver.find_element(By.CSS_SELECTOR, '.layout-open-menu-base.layout-desktop-open-menu.layout-catalog-desktop-menu__open-menu').click()
    time.sleep(5)
    driver.find_element(By.LINK_TEXT, 'BESTSELLERS').click()
    time.sleep(3)
    driver.find_element(By.CSS_SELECTOR, '.media-image__image.media__wrapper--media').click()
    time.sleep(3)

    assert '3.238 RSD/100ML' in driver.find_element(By.CSS_SELECTOR,'.product-detail-unit-price.product-detail-perfume-info-panel__unit-price').text
    close_chrome(driver)

def test_search_parfem():
    driver = load_zara('https://www.zara.com/rs/')

    driver.find_element(By.LINK_TEXT, 'PRETRAŽI').click()
    time.sleep(4)
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys('parfem')
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys(Keys.ENTER)
    time.sleep(4)

    assert 'searchTerm=parfem' in driver.current_url
    assert len(driver.find_elements(By.CSS_SELECTOR, '.media-image__image.media__wrapper--media')) > 0

    close_chrome(driver)

def test_search_znakovi():
    driver = load_zara('https://www.zara.com/rs/')

    driver.find_element(By.LINK_TEXT, 'PRETRAŽI').click()
    time.sleep(4)
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys('!@#$%$**')
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys(Keys.ENTER)
    time.sleep(4)

    assert 'searchTerm=!%40%23%24%25%24**&section=WOMAN' in driver.current_url
    close_chrome(driver)

def test_search_no_results():
    driver = load_zara('https://www.zara.com/rs/')

    driver.find_element(By.LINK_TEXT, 'PRETRAŽI').click()
    time.sleep(4)
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys('xyzxyz987')
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys(Keys.ENTER)
    time.sleep(4)

    assert 'searchTerm=xyzxyz987' in driver.current_url
    close_chrome(driver)



def test_istorija_pretrage():
    driver = load_zara('https://www.zara.com/rs/')

    driver.find_element(By.LINK_TEXT, 'PRETRAŽI').click()
    time.sleep(4)
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys('parfem')
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys(Keys.ENTER)
    time.sleep(3)

    assert 'searchTerm=parfem' in driver.current_url

    driver.back()
    time.sleep(3)

    assert 'search/home' in driver.current_url

    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys('jakna')
    driver.find_element(By.ID, 'search-home-form-combo-input').send_keys(Keys.ENTER)
    time.sleep(3)

    assert 'searchTerm=jakna' in driver.current_url

    driver.back()
    time.sleep(3)
    assert 'search/home' in driver.current_url

    driver.forward()
    time.sleep(3)
    assert 'searchTerm=jakna' in driver.current_url

    close_chrome(driver)

def close_chrome(driver):
    driver.minimize_window()
    driver.quit()