import pytest
from selenium import webdriver
from webdriver_manager.microsoft import EdgeChromiumDriverManager

@pytest.fixture
def setup_browser():
   driver= webdriver.Edge()
   driver.maximize_window()
   driver.implicitly_wait(100)
   driver.get("https://www.saucedemo.com")

   yield driver
   driver.quit()
