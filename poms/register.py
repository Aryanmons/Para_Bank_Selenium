from generic_utility.webdriver import WebDriverUtility
from object_repo import register_loc as loc
import time

class RegisterPage(WebDriverUtility):

    def open_register(self):
        self.driver.find_element('xpath', loc.register_link).click()
        time.sleep(2)

    def fill_form(self, data):

        self.driver.find_element('xpath', loc.firstname).send_keys(data['firstname'])
        time.sleep(1)

        self.driver.find_element('xpath', loc.lastname).send_keys(data['lastname'])
        time.sleep(1)

        self.driver.find_element('xpath', loc.street).send_keys(data['street'])
        time.sleep(1)

        self.driver.find_element('xpath', loc.city).send_keys(data['city'])
        time.sleep(1)

        self.driver.find_element('xpath', loc.state).send_keys(data['state'])
        time.sleep(1)

        self.driver.find_element('xpath', loc.zipcode).send_keys(str(data['zipcode']))
        time.sleep(1)

        self.driver.find_element('xpath', loc.phone).send_keys(str(data['phone']))
        time.sleep(1)

        self.driver.find_element('xpath', loc.ssn).send_keys(str(data['ssn']))
        time.sleep(1)

        self.driver.find_element('xpath', loc.username).send_keys(data['username'])
        time.sleep(1)

        self.driver.find_element('xpath', loc.password).send_keys(data['password'])
        time.sleep(1)

        self.driver.find_element('xpath', loc.repeat_pwd).send_keys(data['password'])
        time.sleep(1)

    def submit(self):
        self.driver.find_element('xpath', loc.register_btn).click()
        time.sleep(5)

    def logout(self):
        self.driver.find_element('xpath', loc.logout_btn).click()
        time.sleep(3)

    def login(self, data):

        self.driver.find_element('xpath', loc.username_btn).send_keys(data['username'])
        time.sleep(1)

        self.driver.find_element('xpath', loc.password_btn).send_keys(data['password'])
        time.sleep(1)

        self.driver.find_element('xpath', loc.login_btn).click()
        time.sleep(3)