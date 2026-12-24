
import helpers
import data
import pages
from selenium import webdriver


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        if not helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            raise Exception("Cannot connect to Urban Routes. Check the server is on and still running")

        print("Connected to the Urban Routes server")

        options = webdriver.ChromeOptions()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})

        cls.driver = webdriver.Chrome(options=options)
        cls.driver.implicitly_wait(5)

    def test_set_route(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        self.page = pages.UrbanRoutesPage(self.driver)

        self.page.set_from(data.ADDRESS_FROM)
        self.page.set_to(data.ADDRESS_TO)

        assert self.page.get_from() == data.ADDRESS_FROM
        assert self.page.get_to() == data.ADDRESS_TO

    def test_select_plan(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        self.page = pages.UrbanRoutesPage(self.driver)

        self.page.set_from(data.ADDRESS_FROM)
        self.page.set_to(data.ADDRESS_TO)
        self.page.click_call_taxi()
        self.page.select_comfort()

        assert self.page.get_selected_tariff() == "Comfort"

    def test_fill_phone_number(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        self.page = pages.UrbanRoutesPage(self.driver)

        self.page.set_from(data.ADDRESS_FROM)
        self.page.set_to(data.ADDRESS_TO)
        self.page.click_call_taxi()

        self.page.click_phone_button()
        self.page.set_phone_number(data.PHONE_NUMBER)
        self.page.click_phone_next()

        code = helpers.retrieve_phone_code(self.driver)
        self.page.set_sms_code(code)
        self.page.confirm_phone()

        assert self.page.get_phone_number() == data.PHONE_NUMBER

    def test_fill_card(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        self.page = pages.UrbanRoutesPage(self.driver)

        self.page.set_from(data.ADDRESS_FROM)
        self.page.set_to(data.ADDRESS_TO)
        self.page.click_call_taxi()

        self.page.click_payment_button()
        self.page.click_add_card()
        self.page.set_card_number(data.CARD_NUMBER)
        self.page.set_card_code(data.CARD_CODE)
        self.page.click_add_card_button()
        self.page.close_payment_modal()

        assert self.page.get_payment_method() != ""

    def test_comment_for_driver(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        self.page = pages.UrbanRoutesPage(self.driver)

        self.page.set_from(data.ADDRESS_FROM)
        self.page.set_to(data.ADDRESS_TO)
        self.page.click_call_taxi()

        self.page.set_comment(data.MESSAGE_FOR_DRIVER)

        assert self.page.get_comment() == data.MESSAGE_FOR_DRIVER

    def test_order_blanket_and_handkerchiefs(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        self.page = pages.UrbanRoutesPage(self.driver)

        self.page.set_from(data.ADDRESS_FROM)
        self.page.set_to(data.ADDRESS_TO)
        self.page.click_call_taxi()

        self.page.click_blanket()

        assert self.page.is_blanket_selected() is True

    def test_order_2_ice_creams(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        self.page = pages.UrbanRoutesPage(self.driver)

        self.page.set_from(data.ADDRESS_FROM)
        self.page.set_to(data.ADDRESS_TO)
        self.page.click_call_taxi()

        self.page.add_ice_cream()

        assert self.page.get_ice_cream_count() == "2"

    def test_car_search_model_appears(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        self.page = pages.UrbanRoutesPage(self.driver)

        self.page.set_from(data.ADDRESS_FROM)
        self.page.set_to(data.ADDRESS_TO)
        self.page.click_call_taxi()

        self.page.select_comfort()
        self.page.set_comment(data.MESSAGE_FOR_DRIVER)
        self.page.click_order_button()

        assert self.page.is_car_search_modal_visible() is True

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
