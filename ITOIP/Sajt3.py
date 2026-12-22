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
    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.PAGE_DOWN)

    time.sleep(3)

    driver.find_element(By.CSS_SELECTOR, '[data-title="Testiranje softvera (QA)"]').click()
    time.sleep(3)

    driver.find_element(By.XPATH,'/html/body/div[2]/main/div/section[1]/div[1]/div[2]/section/div[2]/div[1]/div/div[3]/p[2]/a').click()

    assert 'Testiranje softvera\n(QA) kurs' in driver.find_element(By.ID, 'qa-main-heading').text
    close_chrome(driver)


def test_meni():
    driver = load_ITOIP("https://itoip.rs/")
    time.sleep(2)

    driver.find_element(By.XPATH, "/html/body/div[2]/header/div[1]/div/div[2]/nav/ul/li[2]/a").click()
    time.sleep(2)

    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.TAB * 5)
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, 'a[href="/kursevi/cyber-security"]').click()
    time.sleep(2)

    assert 'KURS SAJBER BEZBEDNOSTI · OSNOVNI (POČETNI + SREDNJI) NIVO' in driver.find_element(By.XPATH,'/html/body/div[2]/main/div/div[1]/div/div/main/section[1]/div/div[1]/div[1]').text
    close_chrome(driver)


def test_kontakt_do_instagrama():
    driver = load_ITOIP("https://itoip.rs/")
    time.sleep(2)

    driver.find_element(By.CSS_SELECTOR, '.font-bold.text-sm').click()
    time.sleep(2)
    driver.find_element(By.XPATH, '/html/body/div[2]/footer/div/div/div[3]/p/a[1]').click()
    time.sleep(4)

    assert len(driver.window_handles) == 2
    driver.switch_to.window(driver.window_handles[1])
    assert driver.current_url == "https://www.instagram.com/itoip.rs/"
    close_chrome(driver)

def test_prazna_prijava():
    driver = load_ITOIP("https://itoip.rs/")
    time.sleep(2)

    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    time.sleep(2)

    assert 'Morate popuniti sva obavezna polja!' in driver.find_element(By.ID, 'itoip_form_error').text
    close_chrome(driver)


def test_neispravna_prijava():
    driver = load_ITOIP("https://itoip.rs/")
    time.sleep(2)

    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.TAB * 90)
    time.sleep(3)

    driver.find_element(By.ID ,'fullname').send_keys("Jk")
    driver.find_element(By.ID, 'phone').send_keys("123456789")
    driver.find_element(By.ID, 'email').send_keys("janak@")
    driver.find_element(By.ID, 'message').send_keys("xyz123")
    time.sleep(2)
    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()
    time.sleep(2)

    assert 'Unesite ispravnu imejl adresu.' in driver.find_element(By.ID, 'itoip_form_error').text
    close_chrome(driver)



def test_svi_kursevi():
    driver = load_ITOIP("https://itoip.rs/")
    time.sleep(3)

    driver.get("https://itoip.rs/kursevi")
    time.sleep(3)

    assert "Kursevi" in driver.find_element(By.TAG_NAME, "h1").text
    assert "Tradicionalni" in driver.find_element(By.TAG_NAME, "body").text
    assert "Online" in driver.find_element(By.TAG_NAME, "body").text
    time.sleep(2)
    close_chrome(driver)



def test_neispravan_telefon_bug():
    driver = load_ITOIP("https://itoip.rs/")
    time.sleep(2)

    driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
    time.sleep(2)

    driver.find_element(By.ID, "fullname").send_keys("Jana")
    driver.find_element(By.ID, "phone").send_keys("abc123")
    driver.find_element(By.ID, "email").send_keys("jana@gmail.com")
    driver.find_element(By.ID, "message").send_keys("Test poruka")

    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()

    time.sleep(4)
    driver.save_screenshot('bug_broj_telefona.png')
    time.sleep(2)

    assert driver.find_element(By.ID, "itoip_form_error").text

    close_chrome(driver)


def test_duga_poruka():
    driver = load_ITOIP("https://itoip.rs/")
    time.sleep(2)

    poruka = "Test poruka " * 1000
    driver.find_element(By.ID, "message").send_keys(poruka)

    assert driver.find_element(By.ID, "message").get_attribute("value") == poruka


    close_chrome(driver)





def close_chrome(driver):
    driver.minimize_window()
    driver.quit()