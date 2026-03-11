import pytest
from selenium import webdriver


@pytest.fixture
def setup():

    opts = webdriver.ChromeOptions()
    opts.add_experimental_option('detach', True)

    driver = webdriver.Chrome(opts)

    driver.get("https://parabank.parasoft.com/parabank/index.htm")
    driver.maximize_window()

    yield driver

    driver.quit()