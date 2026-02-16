from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage:

    def __init__(self,driver):
        self.driver=driver

    def add_backpack_to_cart(self):
        self.driver.find_element(By.ID,"add-to-cart-sauce-labs-backpack").click()

    def add_bike_light(self):
        self.driver.find_element(By.ID,"add-to-cart-sauce-labs-bike-light").click()

    def click_cart(self):
        self.driver.find_element(By.CSS_SELECTOR,"a[class='shopping_cart_link']").click()

    def click_checkout_btn(self):
        self.driver.find_element(By.NAME,"checkout").click()

    def enter_firstname(self,fname):
        self.driver.find_element(By.NAME,"firstName").send_keys(fname)

    def enter_lastname(self,lname):
        self.driver.find_element(By.NAME,"lastName").send_keys(lname)

    def enter_postalcode(self,pcode):
        self.driver.find_element(By.NAME,"postalCode").send_keys(pcode)



    def click_continue(self):
        self.driver.find_element(By.NAME,"continue").click()

    def click_finish_btn(self):
        self.driver.find_element(By.NAME,"finish").click()


    def click_back_home(self):
        self.driver.find_element(By.NAME,"back-to-products").click()


    def dashboard(self,fname,lname,pcode):
        self.add_backpack_to_cart()
        self.add_bike_light()
        self.click_cart()
        self.click_checkout_btn()

        self.enter_firstname(fname)
        self.enter_lastname(lname)
        self.enter_postalcode(pcode)
        self.click_continue()
        self.click_finish_btn()
        self.click_back_home()


