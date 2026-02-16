from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class LoginPage(BasePage):

    #Locators

     USERNAME=(By.NAME,"user-name")
     PASSWORD=(By.NAME,"password")
     LOGIN_BUTTON=(By.NAME,"login-button")

     ERROR_MSG=(By.CSS_SELECTOR,"h3[data-test='error']")


    #actions
     def enter_username(self,username):
         self.wait_for_element(self.USERNAME).send_keys(username)


     def enter_password(self,password):
         self.wait_for_element(self.PASSWORD).send_keys(password)

     def click_login(self):
         self.wait_for_element(self.LOGIN_BUTTON).click()

     def get_error_message(self):
         return self.wait_for_element(self.ERROR_MSG).text

     def login(self,username,password):
         self.enter_username(username)
         self.enter_password(password)
         self.click_login()