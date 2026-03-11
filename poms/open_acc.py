from generic_utility.webdriver import WebDriverUtility
from object_repo import open_acc_loc as loc
from selenium.webdriver.support.ui import Select
import time

class OpenAccountPage(WebDriverUtility):

    def open_new_account(self):
        self.driver.find_element('xpath', loc.open_new_account).click()
        time.sleep(3)

    def select_account(self):

        dropdown1 = self.driver.find_element('xpath', loc.account_type)
        Select(dropdown1).select_by_visible_text("SAVINGS")

        time.sleep(3)

        dropdown2 = self.driver.find_element('xpath', loc.from_account)
        Select(dropdown2).select_by_index(0)

        time.sleep(2)

    def create_account(self):
        self.driver.find_element('xpath', loc.open_btn).click()
        time.sleep(3)