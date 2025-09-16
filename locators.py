from selenium.webdriver.common.by import By

# Главная страница 
class MainPageLocators:
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")          # Кнопка "Войти в аккаунт" на главной странице
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")     # Кнопка перехода в Личный кабинет в шапке сайта
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")             # Кнопка перехода в Конструктор бургеров в шапке сайта
    LOGO = (By.CLASS_NAME, "AppHeader_header__logo__2D0X2")                  # Логотип Stellar Burgers в шапке сайта
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")           # Кнопка "Оформить заказ" - индикатор успешной авторизации 

# Страница Авторизации
class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, '//input[@name="name"]')                        # Поле для ввода email при авторизации
    PASSWORD_INPUT = (By.NAME, 'Пароль')                                     # Поле для ввода пароля при авторизации
    LOGIN_BUTTON_FORM = (By.XPATH, "//button[text()='Войти']")               # Кнопка "Войти" на форме авторизации
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")           # Ссылка "Зарегистрироваться" 
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")   # Ссылка "Восстановить пароль"
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")                           # Ссылка "Войти" на страницах регистрации и восстановления пароля
    
# Страница Регистрации 
class RegistrationPageLocators:
    NAME_INPUT = (By.NAME, 'name')                                              # Поле для ввода имени при регистрации
    REG_EMAIL_INPUT = (By.XPATH, "(//input[@type='text' and @name='name'])[2]") # Поле для ввода email при регистрации
    REG_PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")                  # Поле для ввода пароля при регистрации
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")       # Кнопка "Зарегистрироваться"
    PASSWORD_ERROR = (By.XPATH, "//p[contains(@class, 'input__error')]")        # Сообщение об ошибке валидации пароля
   
# Разделы конструктора
class ConstructorLocators:
    BUNS_SECTION = (By.XPATH, "//span[text()='Булки']")                # Вкладка "Булки" в конструкторе
    SAUCES_SECTION = (By.XPATH, "//span[text()='Соусы']")              # Вкладка "Соусы" в конструкторе
    FILLINGS_SECTION = (By.XPATH, "//span[text()='Начинки']")          # Вкладка "Начинки" в конструкторе
    ACTIVE_SECTION = (By.CLASS_NAME, "tab_tab_type_current__2BEPc")    # Индикатор активного раздела в конструкторе


# Выход из личного кабинета 
class PersonalAccountLocators:
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")             # Кнопка "Выход" для выхода из учетной записи в личном кабинете
