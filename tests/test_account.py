from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators import MainPage, AccountPage, LoginPage

class TestAccount:

    def test_go_to_personal_account(self, driver, base_url, authorized_user):
        driver.get(base_url)
        driver.find_element(*MainPage.PERSONAL_ACCOUNT_LINK).click()

        profile = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AccountPage.PROFILE_LINK))
        
        assert profile.is_displayed()
        assert '/account' in driver.current_url


    def test_logout(self, driver, base_url, authorized_user):
        driver.get(base_url + "account/profile")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AccountPage.LOGOUT_BUTTON))
        driver.find_element(*AccountPage.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.url_contains("/login"))
        
        assert "/login" in driver.current_url

        driver.get(base_url + "account")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPage.EMAIL_INPUT))
        
        assert "/login" in driver.current_url