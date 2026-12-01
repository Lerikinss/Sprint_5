import os
import pytest
from selenium import webdriver

from generators import generate_email, generate_password
from locators import RegisterPage, LoginPage, MainPage

from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

BASE_URL = os.getenv("BASE_URL", "https://stellarburgers.education-services.ru/")

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    yield browser
    browser.quit()

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def registered_user(driver, base_url):
    email = generate_email()
    password = generate_password()
    
    driver.get(base_url + 'register')
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(RegisterPage.NAME_INPUT))
    driver.find_element(*RegisterPage.NAME_INPUT).send_keys('Валерия')
    driver.find_element(*RegisterPage.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegisterPage.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegisterPage.REGISTER_BUTTON).click()

    WebDriverWait(driver, 10).until(expected_conditions.url_contains('/login'))
    return email, password

@pytest.fixture
def authorized_user(driver, base_url, registered_user):
    email, password = registered_user

    driver.get(base_url + 'login')
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(LoginPage.EMAIL_INPUT))
    driver.find_element(*LoginPage.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginPage.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(MainPage.ORDER_BUTTON))
    
    return email, password