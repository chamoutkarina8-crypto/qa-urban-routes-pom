
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class UrbanRoutesPage:

    # Direcciones
    FROM_LOCATOR = (By.ID, 'from')
    TO_LOCATOR = (By.ID, 'to')

    # Tarifa Comfort
    COMFORT_LOCATOR = (By.XPATH, '//div[contains(text(), "Comfort")]')
    CALL_TAXI_LOCATOR = (By.XPATH, '//button[contains(text(), "Pedir un taxi")]')
    SELECTED_TARIFF_LOCATOR = (By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-title"]')

    # Número de teléfono
    PHONE_BUTTON_LOCATOR = (By.XPATH, '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]')
    PHONE_INPUT_LOCATOR = (By.ID, 'phone')
    PHONE_NEXT_LOCATOR = (By.CSS_SELECTOR, '.full')
    SMS_CODE_LOCATOR = (By.ID, 'code')
    PHONE_CONFIRM_LOCATOR = (By.XPATH, '//button[contains(text(), "Confirmar")]')
    PHONE_SAVED_LOCATOR = (By.CLASS_NAME, 'np-text')

    # Método de pago
    PAYMENT_BUTTON_LOCATOR = (By.XPATH, '//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]')
    ADD_CARD_LOCATOR = (By.XPATH, '//div[contains(text(), "Agregar tarjeta")]')
    CARD_NUMBER_LOCATOR = (By.ID, 'number')
    CARD_CODE_LOCATOR = (By.XPATH, '//input[@class="card-input" and @id="code"]')
    CARD_ADD_LOCATOR = (By.XPATH, '//button[contains(text(), "Agregar")]')
    CARD_CLOSE_LOCATOR = (By.XPATH, '//div[@class="payment-picker open"]//button[@class="close-button section-close"]')
    PAYMENT_SAVED_LOCATOR = (By.CLASS_NAME, 'pp-value-text')

    # Comentario para el conductor
    COMMENT_LOCATOR = (By.ID, 'comment')

    # Manta y pañuelos
    BLANKET_LOCATOR = (By.CLASS_NAME, 'switch')
    BLANKET_CHECKBOX_LOCATOR = (By.CLASS_NAME, 'switch-input')

    # Helados
    ICE_CREAM_PLUS_LOCATOR = (By.CLASS_NAME, 'counter-plus')
    ICE_CREAM_COUNT_LOCATOR = (By.CLASS_NAME, 'counter-value')

    # Reserva
    ORDER_BUTTON_LOCATOR = (By.CLASS_NAME, 'smart-button-wrapper')
    CAR_SEARCH_MODAL_LOCATOR = (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver

    # Métodos para las direcciones
    def set_from(self, from_address):
        self.driver.find_element(*self.FROM_LOCATOR).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.TO_LOCATOR).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.FROM_LOCATOR).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.TO_LOCATOR).get_property('value')

    # Seleccionar tarifa Comfort
    def select_comfort(self):
        self.driver.find_element(*self.COMFORT_LOCATOR).click()

    def get_selected_tariff(self):
        return self.driver.find_element(*self.SELECTED_TARIFF_LOCATOR).text

    # Botón para pedir taxi
    def click_call_taxi(self):
        self.driver.find_element(*self.CALL_TAXI_LOCATOR).click()

    # Número de teléfono
    def click_phone_button(self):
        self.driver.find_element(*self.PHONE_BUTTON_LOCATOR).click()

    def set_phone_number(self, phone_number):
        self.driver.find_element(*self.PHONE_INPUT_LOCATOR).send_keys(phone_number)

    def click_phone_next(self):
        self.driver.find_element(*self.PHONE_NEXT_LOCATOR).click()

    def set_sms_code(self, code):
        self.driver.find_element(*self.SMS_CODE_LOCATOR).send_keys(code)

    def confirm_phone(self):
        self.driver.find_element(*self.PHONE_CONFIRM_LOCATOR).click()

    def get_phone_number(self):
        return self.driver.find_element(*self.PHONE_SAVED_LOCATOR).text

    # Método de pago
    def click_payment_button(self):
        self.driver.find_element(*self.PAYMENT_BUTTON_LOCATOR).click()

    def click_add_card(self):
        self.driver.find_element(*self.ADD_CARD_LOCATOR).click()

    def set_card_number(self, card_number):
        self.driver.find_element(*self.CARD_NUMBER_LOCATOR).send_keys(card_number)

    def set_card_code(self, card_code):
        self.driver.find_element(*self.CARD_CODE_LOCATOR).send_keys(card_code)

    def click_add_card_button(self):
        self.driver.find_element(*self.CARD_ADD_LOCATOR).click()

    def close_payment_modal(self):
        self.driver.find_element(*self.CARD_CLOSE_LOCATOR).click()

    def get_payment_method(self):
        return self.driver.find_element(*self.PAYMENT_SAVED_LOCATOR).text

    # Comentario para el conductor
    def set_comment(self, comment):
        self.driver.find_element(*self.COMMENT_LOCATOR).send_keys(comment)

    def get_comment(self):
        return self.driver.find_element(*self.COMMENT_LOCATOR).get_property('value')

    # Manta y pañuelos
    def click_blanket(self):
        self.driver.find_element(*self.BLANKET_LOCATOR).click()

    def is_blanket_selected(self):
        return self.driver.find_element(*self.BLANKET_CHECKBOX_LOCATOR).is_selected()

    # Helados
    def add_ice_cream(self):
        for i in range(2):
            button = self.driver.find_element(*self.ICE_CREAM_PLUS_LOCATOR)
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});",
                button
            )
            WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(self.ICE_CREAM_PLUS_LOCATOR)
            )
            button.click()

    def get_ice_cream_count(self):
        return self.driver.find_element(*self.ICE_CREAM_COUNT_LOCATOR).text

    # Reserva
    def click_order_button(self):
        self.driver.find_element(*self.ORDER_BUTTON_LOCATOR).click()

    def is_car_search_modal_visible(self):
        return self.driver.find_element(*self.CAR_SEARCH_MODAL_LOCATOR).is_displayed()
