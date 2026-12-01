import pytest
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators import MainPage, AccountPage

class TestConstructor:

    def test_constructor_link_from_account(self, driver, base_url, authorized_user):
        driver.get(base_url + "account/profile")
        driver.find_element(*MainPage.CONSTRUCTOR_LINK).click()

        title = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPage.TITLE))
        assert title.is_displayed()


    def test_logo_link_from_account(self, driver, base_url, authorized_user):
        driver.get(base_url + "account/profile")
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AccountPage.PROFILE_LINK))
        driver.find_element(*MainPage.LOGO_LINK).click()

        title = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPage.TITLE))
        assert title.is_displayed()


    @pytest.mark.parametrize("pre_tab, tab, section, name", [
        (MainPage.TAB_SAUCES, MainPage.TAB_BUNS, MainPage.SECTION_BUNS, "Булки"),
        (MainPage.TAB_FILLINGS, MainPage.TAB_SAUCES, MainPage.SECTION_SAUCES, "Соусы"),
        (MainPage.TAB_SAUCES, MainPage.TAB_FILLINGS, MainPage.SECTION_FILLINGS, "Начинки"),
    ])
    def test_constructor_tabs(self, driver, base_url, pre_tab, tab, section, name):
        driver.get(base_url)

        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(pre_tab)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(tab)).click()

        active = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPage.ACTIVE_TAB))
        heading = driver.find_element(*section)
        assert active.text == name
        assert heading.is_displayed()