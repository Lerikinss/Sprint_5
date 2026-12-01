from selenium.webdriver.common.by import By

class MainPage:
    TAB_SAUCES = (By.XPATH, ".//span[text()='Соусы']")
    TAB_BUNS = (By.XPATH, ".//span[text()='Булки']")
    TAB_FILLINGS = (By.XPATH, ".//span[text()='Начинки']")
    ACTIVE_TAB = (By.XPATH, ".//div[contains(@class,'tab_tab_type_current')]")
    ORDER_BUTTON = (By.XPATH, ".//button[text()='Оформить заказ']")
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    PERSONAL_ACCOUNT_LINK = (By.XPATH, ".//a[contains(@href, 'account')]")
    CONSTRUCTOR_LINK = (By.XPATH, ".//p[text()='Конструктор']/parent::a")
    LOGO_LINK = (By.XPATH, ".//div[contains(@class, 'logo')]//a")
    TITLE = (By.XPATH, ".//h1[text()='Соберите бургер']")
    SECTION_BUNS = (By.XPATH, ".//h2[text()='Булки']")
    SECTION_SAUCES = (By.XPATH, ".//h2[text()='Соусы']")
    SECTION_FILLINGS = (By.XPATH, ".//h2[text()='Начинки']")

class LoginPage:
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input")
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']")

class RegisterPage:
    NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/following-sibling::input")
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input")
    REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']")
    PASSWORD_ERROR = (By.XPATH, ".//p[contains(@class, 'input__error')]")
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")

class ForgotPasswordPage:
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    LOGIN_LINK = (By.XPATH, ".//a[text()='Войти']")

class AccountPage:
    PROFILE_LINK = (By.XPATH, ".//a[text()='Профиль']")
    LOGOUT_BUTTON = (By.XPATH, ".//button[text()='Выход']")