
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import os
import time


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


def test_projects():
    driver = load_Intens("https://intens-tech.com/")
    driver.find_element(By.LINK_TEXT, 'Projects').click()
    time.sleep(2)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)

    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, 'a[href="/projects?projectId=66d5d55c4d14c7cd7ca43572"]').click()
    time.sleep(2)

    assert 'Selenium' in driver.find_element(By.TAG_NAME, 'body').text
    time.sleep(2)
    close_chrome(driver)


def test_pogresan_email():
    driver = load_Intens("https://intens-tech.com/contact?topic=applyForJob#contact_form")
    time.sleep(2)
    driver.find_element(By.ID, 'name').send_keys('Jana')
    driver.find_element(By.ID, 'email').send_keys('Jana.gmail.com')
    driver.find_element(By.ID, 'message').send_keys('something')
    driver.find_element(By.ID, 'cv').send_keys(os.path.abspath('cv_test.docx'))
    time.sleep(2)
    driver.find_element(By.ID, 'privacy-policy').click()
    time.sleep(35)
    driver.find_element(By.CSS_SELECTOR, '[data-cy="contact-form-submit-button"]').click()

    email = driver.find_element(By.ID, 'email')

    assert driver.execute_script("return arguments[0].validationMessage", email) == "Please include an '@' in the email address. 'Jana.gmail.com' is missing an ""'@'."
    close_chrome(driver)



def test_povratak_na_pocetnu():
    driver = load_Intens("https://intens-tech.com/contact?topic=applyForJob#contact_form")
    time.sleep(3)

    driver.find_element(By.CSS_SELECTOR, 'a[href="/"]').click()
    time.sleep(3)

    assert driver.current_url.rstrip('/') == 'https://intens-tech.com'

    close_chrome(driver)



def test_technologies():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(2)

    driver.find_element(By.LINK_TEXT, "Technologies").click()
    time.sleep(2)

    selenium = driver.find_element(By.CSS_SELECTOR, 'img[title="Selenium"]')

    assert selenium.is_displayed()


    close_chrome(driver)


def test_svetlo():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR,'[aria-label="Switch theme"]').click()
    time.sleep(10)

    assert driver.find_element(By.CSS_SELECTOR,'[data-testid="moon-icon"]')
    close_chrome(driver)



def test_services_stranica():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(2)
    driver.find_element(By.LINK_TEXT, 'Services').click()
    time.sleep(2)
    assert 'services' in driver.current_url.lower() or 'Services' in driver.find_element(By.TAG_NAME, 'body').text
    close_chrome(driver)


def test_linkedin_link():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(2)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, '[data-testid="linkedin-icon"]').click()
    time.sleep(2)
    driver.switch_to.window(driver.window_handles[-1])
    assert 'linkedin' in driver.current_url.lower()
    close_chrome(driver)


def test_reset_forme_posle_refresha():
    driver = load_Intens("https://intens-tech.com/contact?topic=applyForJob#contact_form")
    time.sleep(2)

    driver.find_element(By.ID, "name").send_keys("Jana")
    driver.find_element(By.ID, "email").send_keys("jana@test.com")
    driver.find_element(By.ID, "message").send_keys("Neka poruka")
    time.sleep(1)

    driver.refresh()
    time.sleep(2)

    assert driver.find_element(By.ID, "name").get_attribute("value") == ""
    assert driver.find_element(By.ID, "email").get_attribute("value") == ""
    assert driver.find_element(By.ID, "message").get_attribute("value") == ""
    close_chrome(driver)



def test_pocetak_preko_loga():
    driver = load_Intens("https://intens-tech.com/projects")
    time.sleep(2)

    driver.find_element(By.CSS_SELECTOR, 'a[href="/"]').click()
    time.sleep(2)

    assert driver.current_url.rstrip("/") == "https://intens-tech.com"
    close_chrome(driver)


def test_browser_forward():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(2)

    driver.find_element(By.LINK_TEXT, "Projects").click()
    time.sleep(2)
    url_projects = driver.current_url

    driver.back()
    time.sleep(2)
    driver.forward()
    time.sleep(2)

    assert driver.current_url == url_projects
    close_chrome(driver)


def test_scroll():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(2)

    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
    time.sleep(1)

    assert driver.find_element(By.TAG_NAME, "footer").is_displayed()

    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.HOME)
    time.sleep(1)

    assert driver.find_element(By.TAG_NAME, "h1").is_displayed()
    close_chrome(driver)


def test_instagram_link():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(2)
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
    time.sleep(1)
    driver.find_element(By.CSS_SELECTOR, '[data-testid="instagram-icon"]').click()
    time.sleep(2)
    driver.switch_to.window(driver.window_handles[-1])
    assert 'instagram' in driver.current_url.lower()
    close_chrome(driver)


def test_services_QA():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(2)
    driver.find_element(By.LINK_TEXT, 'Services').click()
    time.sleep(2)
    driver.find_element(By.LINK_TEXT, 'Quality Assurance').click()
    time.sleep(2)

    assert 'QA Automation and Manual Testing' in driver.find_element(By.CSS_SELECTOR, '.whitespace-pre-wrap.text-center').text
    close_chrome(driver)


def test_services_managed():
    driver = load_Intens("https://intens-tech.com/")
    time.sleep(2)
    driver.find_element(By.LINK_TEXT, 'Services').click()
    time.sleep(2)


    driver.find_element(By.LINK_TEXT, 'Managed Services').click()
    time.sleep(2)

    assert 'Monitoring and System Administration, First and Second Level Support' in driver.find_element(By.CSS_SELECTOR, '.whitespace-pre-wrap.text-center').text
    close_chrome(driver)


def close_chrome(driver):
    driver.minimize_window()
    driver.quit()