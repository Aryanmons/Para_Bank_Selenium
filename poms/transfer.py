from generic_utility.webdriver import WebDriverUtility
from object_repo import transfer_loc as loc
from selenium.webdriver.support.ui import Select
import time

class TransferPage(WebDriverUtility):

    def transfer_money(self):

        self.driver.find_element('xpath', loc.transfer_funds).click()
        time.sleep(3)

        self.driver.find_element('xpath', loc.amount).send_keys("500")
        time.sleep(2)

        dropdown1 = self.driver.find_element('xpath', loc.from_account)
        Select(dropdown1).select_by_index(0)
        time.sleep(2)

        dropdown2 = self.driver.find_element('xpath', loc.to_account)
        Select(dropdown2).select_by_index(1)
        time.sleep(2)

        self.driver.find_element('xpath', loc.transfer_btn).click()
        time.sleep(3)