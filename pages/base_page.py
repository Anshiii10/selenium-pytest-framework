from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as Ec
from selenium.webdriver.common.by import By

class BasePage:

    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,100)


    def find(self,locator):
        return self.wait.until(Ec.presence_of_element_located(locator))

    def click(self,locator):
        element=self.wait.until(Ec.element_to_be_clickable(locator))
        element.click()

    def type(self,locator,text):
        element=self.wait.until(Ec.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def is_visible(self,locator):
        try:
            self.wait.until(Ec.visibility_of_element_located(locator))
            return True
        except:
            return False

    def get_text(self,locator):
        element=self.wait.until(Ec.visibility_of_element_located(locator))
        return element.text


    def wait_for_element(self,locator):
        return self.wait.until(Ec.visibility_of_element_located(locator))


    def scroll_to(self,locator):
        element=self.find(locator)
        self.driver.execute_script("argument[0].scrollIntoView();",element)









