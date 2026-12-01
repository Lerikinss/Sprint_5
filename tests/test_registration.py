from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from generators import generate_email, generate_password
from locators import RegisterPage

class TestRegistration:

    def test_successful_registration(self, driver, base_url):
        driver.get(base_url + 'register')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegisterPage.NAME_INPUT))
        
        email = generate_email()
        password = generate_password()

        driver.find_element(*RegisterPage.NAME_INPUT).send_keys('Валерия')
        driver.find_element(*RegisterPage.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegisterPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegisterPage.REGISTER_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_contains("/login"))
        assert '/login' in driver.current_url

    def test_registration_short_password(self, driver, base_url):
        driver.get(base_url + 'register')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegisterPage.NAME_INPUT))

        email = generate_email()
        password = '12345'

        driver.find_element(*RegisterPage.NAME_INPUT).send_keys('Валерия')
        driver.find_element(*RegisterPage.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegisterPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegisterPage.REGISTER_BUTTON).click() 

        error = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegisterPage.PASSWORD_ERROR))

        assert error.text == 'Некорректный пароль'