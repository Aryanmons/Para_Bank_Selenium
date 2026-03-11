from generic_utility.webdriver import WebDriverUtility
from object_repo import account_over_loc as loc
import time

class AccountOverviewPage(WebDriverUtility):

    def open_overview(self):
        self.driver.find_element('xpath', loc.accounts_overview).click()
        time.sleep(3)

    def logout(self):
        self.driver.find_element('xpath', loc.logout).click()
        time.sleep(3)