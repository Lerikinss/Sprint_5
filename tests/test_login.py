from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators import RegisterPage, MainPage, LoginPage, ForgotPasswordPage

class TestLogin:

    def test_login_from_main_page(self, driver, base_url, registered_user):
        email, password = registered_user

        driver.get(base_url)
        driver.find_element(*MainPage.LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()

        order_button = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPage.ORDER_BUTTON))

        assert order_button.is_displayed()

    def test_login_from_personal_account(self, driver, base_url, registered_user):
        email, password = registered_user

        driver.get(base_url)
        driver.find_element(*MainPage.PERSONAL_ACCOUNT_LINK).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()
        
        order_button = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPage.ORDER_BUTTON))
        
        assert order_button.is_displayed()


    def test_login_from_register_page(self, driver, base_url, registered_user):
        email, password = registered_user

        driver.get(base_url + 'register')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegisterPage.LOGIN_LINK))
        driver.find_element(*RegisterPage.LOGIN_LINK).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()
        
        order_button = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPage.ORDER_BUTTON))

        assert order_button.is_displayed()


    def test_login_from_forgot_password_page(self, driver, base_url, registered_user):
        email, password = registered_user

        driver.get(base_url + 'forgot-password')
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(ForgotPasswordPage.LOGIN_LINK))
        driver.find_element(*ForgotPasswordPage.LOGIN_LINK).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(email)
        driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*LoginPage.LOGIN_BUTTON).click()
        
        order_button = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPage.ORDER_BUTTON))

        assert order_button.is_displayed()