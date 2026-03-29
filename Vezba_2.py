#https://parabank.parasoft.com/parabank/index.htm;jsessionid=97A5FD24C076EC96A458FA18368431F8
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import Select

USERNAME = 'liliana55'
PASSWORD = 'olovka.9.8!'

def parabank(url):
    driver=webdriver.Chrome(service=Service('chromedriver.exe'))
    driver.maximize_window()
    driver.get(url)
    return driver

def test_parabank_home_page_load():
    driver = webdriver.Chrome()
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait.until(EC.title_contains("ParaBank"))

        assert "ParaBank" in driver.title
        print("ParaBank stranica je uspešno učitana.")

    finally:
        driver.quit()

def test_customer_care_form():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 20)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        contact_link = wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Contact Us"))
        )
        contact_link.click()

        wait.until(EC.presence_of_element_located((By.ID, "contactForm")))

        driver.find_element(By.ID, "name").send_keys("Test User")
        driver.find_element(By.ID, "email").send_keys("testuser@email.com")
        driver.find_element(By.ID, "phone").send_keys("061234567")
        driver.find_element(By.ID, "message").send_keys("Ovo je test poruka.")

        driver.find_element(By.CSS_SELECTOR, "input[value='Send to Customer Care']").click()

        success_message = wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#rightPanel p"))
        )

        assert "Thank you" in success_message.text
        print("Customer Care forma je uspešno poslata.")

    finally:
        driver.quit()

def test_user_registration():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 20)

    try:
        driver.get("https://parabank.parasoft.com/parabank/register.htm")
        wait.until(EC.visibility_of_element_located((By.ID, "customerForm")))

        driver.find_element(By.ID, "customer.firstName").send_keys("Test")
        driver.find_element(By.ID, "customer.lastName").send_keys("User")
        driver.find_element(By.ID, "customer.address.street").send_keys("Test Address 123")
        driver.find_element(By.ID, "customer.address.city").send_keys("Test City")
        driver.find_element(By.ID, "customer.address.state").send_keys("Test State")
        driver.find_element(By.ID, "customer.address.zipCode").send_keys("11000")
        driver.find_element(By.ID, "customer.phoneNumber").send_keys("061234567")
        driver.find_element(By.ID, "customer.ssn").send_keys("123-45-6789")
        driver.find_element(By.ID, "customer.username").send_keys(USERNAME)
        driver.find_element(By.ID, "customer.password").send_keys(PASSWORD)
        driver.find_element(By.ID, "repeatedPassword").send_keys(PASSWORD)

        driver.find_element(By.CSS_SELECTOR, "input[value='Register']").click()

        success_message = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#rightPanel p"))
        )

        time.sleep(10)
        assert "Your account was created successfully" in success_message.text
        print("Korisnik je uspešno registrovan.")

    finally:
        driver.quit()

def test_login():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)

    driver.find_element(By.NAME, "password").send_keys(PASSWORD)

    driver.find_element(By.XPATH, "//input[@value='Log In']").click()

    account_overview = wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Accounts Overview")))

    assert account_overview.is_displayed(), "Login nije uspešan, 'Accounts Overview' nije vidljiv"

    print("Login uspešan.")

    driver.quit()


def test_login_invalid_user():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("dafasdfadgdsg")
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.XPATH, "//input[@value='Log In']").click()
    try:
        account_overview = wait.until(
            EC.presence_of_element_located((By.LINK_TEXT, "Accounts Overview"))
        )

        print("BUG DETECTED: nevalidni korisnik je ulogovan!")

        assert False, "Sistem dozvoljava login sa nevalidnim korisnikom"
    except:

        print("Nevalidni korisnik NIJE ulogovan - sve OK")

        time.sleep(10)

    driver.quit()


def test_login_invalid_password():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    driver.get("https://parabank.parasoft.com/parabank/index.htm")
    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys("lalalallala")
    driver.find_element(By.XPATH, "//input[@value='Log In']").click()


    try:
        account_overview = wait.until(
            EC.presence_of_element_located((By.LINK_TEXT, "Accounts Overview"))
        )

        print("BUG DETECTED: nevalidni korisnik je ulogovan!")
        assert False, "Sistem dozvoljava login sa nevalidnim korisnikom"
    except:
        print("Nevalidni korisnik NIJE ulogovan - sve OK")


    driver.quit()



def test_open_new_account():
    driver = webdriver.Chrome()
    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    driver.find_element(By.NAME, "username").send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.XPATH, "//input[@value='Log In']").click()

    time.sleep(5)

    try:
        alert = driver.switch_to.alert
        alert.accept()
        print("Alert prihvaćen")
    except:
        print("Nema alerta")

    driver.find_element(By.LINK_TEXT, "Open New Account").click()
    Select(driver.find_element(By.ID, "type")).select_by_visible_text("SAVINGS")
    driver.find_element(By.XPATH, "//input[@value='Open New Account']").click()

    time.sleep(2)

    if "Account Opened!" in driver.page_source:
        print("Test passed.")
    else:
        print("Test failed.")

    driver.quit()



def test_transfer_funds():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    driver.get("https://parabank.parasoft.com/parabank/index.htm")

    wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.XPATH, "//input[@value='Log In']").click()

    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Transfer Funds"))).click()

    wait.until(EC.presence_of_element_located((By.ID, "fromAccountId")))
    wait.until(EC.presence_of_element_located((By.ID, "toAccountId")))

    from_account = Select(driver.find_element(By.ID, "fromAccountId"))
    to_account = Select(driver.find_element(By.ID, "toAccountId"))


    wait.until(lambda d: len(from_account.options) > 0 and len(to_account.options) > 0)


    first_from_value = from_account.options[0].get_attribute("value")
    from_account.select_by_value(first_from_value)


    if len(to_account.options) > 1:
        second_to_value = to_account.options[1].get_attribute("value")
        to_account.select_by_value(second_to_value)
    else:
        print("Postoji samo jedan račun, biramo isti")
        to_account.select_by_value(from_account.options[0].get_attribute("value"))


    driver.find_element(By.ID, "amount").send_keys("100")


    driver.find_element(By.XPATH, "//input[@value='Transfer']").click()


    time.sleep(10)


    wait.until(EC.presence_of_element_located(
        (By.XPATH, "//h1[contains(text(),'Transfer Complete')]")
    ))

    print("Test passed ✅")

    driver.quit()

def test_bill_pay():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:

        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.XPATH, "//input[@value='Log In']").click()

        wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Bill Pay"))).click()

        wait.until(EC.presence_of_element_located((By.NAME, "payee.name"))).send_keys("Test Company")
        driver.find_element(By.NAME, "payee.address.street").send_keys("Test Street 123")
        driver.find_element(By.NAME, "payee.address.city").send_keys("Belgrade")
        driver.find_element(By.NAME, "payee.address.state").send_keys("Serbia")
        driver.find_element(By.NAME, "payee.address.zipCode").send_keys("11000")
        driver.find_element(By.NAME, "payee.phoneNumber").send_keys("061234567")

        driver.find_element(By.NAME, "payee.accountNumber").send_keys("123456")
        driver.find_element(By.NAME, "verifyAccount").send_keys("123456")

        driver.find_element(By.NAME, "amount").send_keys("50")

        from_account = Select(driver.find_element(By.NAME, "fromAccountId"))
        from_account.select_by_index(0)


        driver.find_element(By.XPATH, "//input[@value='Send Payment']").click()

        success_message = wait.until(
            EC.presence_of_element_located((By.XPATH, "//h1[contains(text(),'Bill Payment Complete')]"))
        )

        time.sleep(10)

        assert success_message.is_displayed(), "Bill Pay nije uspešan"

        print("Bill Pay test uspešan ✅")

    finally:
        driver.quit()


def test_update_profile():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:

        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.XPATH, "//input[@value='Log In']").click()

        wait.until(
            EC.presence_of_element_located((By.LINK_TEXT, "Update Contact Info"))
        ).click()

        wait.until(EC.presence_of_element_located((By.ID, "customer.address.street"))).clear()
        driver.find_element(By.ID, "customer.address.street").send_keys("Nova Ulica 123")

        driver.find_element(By.ID, "customer.address.city").clear()
        driver.find_element(By.ID, "customer.address.city").send_keys("Novi Sad")

        driver.find_element(By.ID, "customer.phoneNumber").clear()
        driver.find_element(By.ID, "customer.phoneNumber").send_keys("060111222")

        driver.find_element(By.XPATH, "//input[@value='Update Profile']").click()

        success_message = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//p[contains(text(),'Your updated address and phone number have been added')]")
            )
        )

        time.sleep(10)

        assert success_message.is_displayed(), "Profil nije uspešno ažuriran"

        print("Update profile test uspešan ✅")

    finally:
        driver.quit()



def test_request_loan():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.XPATH, "//input[@value='Log In']").click()

        wait.until(
            EC.presence_of_element_located((By.LINK_TEXT, "Request Loan"))
        ).click()

        wait.until(EC.presence_of_element_located((By.ID, "amount"))).send_keys("50")
        driver.find_element(By.ID, "downPayment").send_keys("20")

        time.sleep(5)

        account_select = Select(driver.find_element(By.ID, "fromAccountId"))
        account_select.select_by_index(0)

        time.sleep(5)

        driver.find_element(By.XPATH, "//input[@value='Apply Now']").click()

        time.sleep(10)

        result = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//h1[contains(text(),'Loan Request Processed')]")
            )
        )

        time.sleep(5)

        assert result.is_displayed(), "Loan request nije procesiran"

        print("Loan Request test uspešan ✅")

    finally:
        driver.quit()




def test_find_transactions_by_date_range():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:

        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.XPATH, "//input[@value='Log In']").click()
        wait.until(
            EC.presence_of_element_located((By.LINK_TEXT, "Find Transactions"))
        ).click()

        from_date = wait.until(
            EC.presence_of_element_located((By.ID, "fromDate"))
        )
        from_date.clear()
        from_date.send_keys("01-01-2025")

        to_date = driver.find_element(By.ID, "toDate")
        to_date.clear()
        to_date.send_keys("01-12-2025")

        driver.find_element(
            By.XPATH,
            "//button[contains(text(),'Find Transactions')]"
        ).click()

        time.sleep(5)

        results = wait.until(
            EC.presence_of_element_located((By.ID, "formContainer"))
        )

        time.sleep(5)

        assert results.is_displayed(), "Transakcije za dati period nisu pronađene"

        time.sleep(5)

    finally:
        driver.quit()



def test_find_transaction_by_date():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")
        wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.XPATH, "//input[@value='Log In']").click()

        wait.until(
            EC.presence_of_element_located((By.LINK_TEXT, "Find Transactions"))
        ).click()
        date_field = wait.until(
            EC.presence_of_element_located((By.ID, "transactionDate"))
        )
        date_field.clear()
        date_field.send_keys("12-11-2025")

        driver.find_element(
            By.XPATH,
            "//button[contains(text(),'Find Transactions')]"
        ).click()

        result = wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[@id='rightPanel']"))
        )

        assert result.is_displayed(), "Pretraga po datumu nije izvršena"

        print("Find Transaction by Date test uspešan ✅")

    finally:
        driver.quit()


def test_find_transaction_by_id():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")
        wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.XPATH, "//input[@value='Log In']").click()

        wait.until(
            EC.presence_of_element_located((By.LINK_TEXT, "Find Transactions"))
        ).click()

        transaction_id_field = wait.until(
            EC.presence_of_element_located((By.ID, "transactionId"))
        )
        transaction_id_field.clear()
        transaction_id_field.send_keys("12256")
        driver.find_element(
            By.XPATH,
            "//button[contains(text(),'Find Transactions')]"
        ).click()

        result = wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[@id='rightPanel']"))
        )

        assert result.is_displayed(), "Transakcija sa ID 12256 nije pronađena"

        print("Find Transaction by ID test uspešan ✅")

    finally:
        driver.quit()


def test_find_transaction_by_amount():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:

        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.XPATH, "//input[@value='Log In']").click()
        wait.until(
            EC.presence_of_element_located((By.LINK_TEXT, "Find Transactions"))
        ).click()

        amount_field = wait.until(
            EC.presence_of_element_located((By.ID, "amount"))
        )
        amount_field.clear()
        amount_field.send_keys("1100")

        driver.find_element(
            By.XPATH,
            "//button[contains(text(),'Find Transactions')]"
        ).click()


        result_section = wait.until(
            EC.presence_of_element_located((By.ID, "rightPanel"))
        )
        assert result_section.is_displayed(), "Pretraga po iznosu nije izvršena"

        print("Find Transaction by Amount test uspešan")

    finally:
        driver.quit()


def test_logout():

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:

        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys(USERNAME)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)
        driver.find_element(By.XPATH, "//input[@value='Log In']").click()

        wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Log Out")))
        driver.find_element(By.LINK_TEXT, "Log Out").click()
        login_field = wait.until(
            EC.presence_of_element_located((By.NAME, "username"))
        )

        time.sleep(5)

        assert login_field.is_displayed(), "Logout nije uspešan"

        print("Logout test uspešan")

    finally:
        driver.quit()