from object_repository.myntra_locators import Myntra_Locators
myn=Myntra_Locators()
class Myntra_login_page():
    def __init__(self,driver):
        self.driver=driver
    def profile_icon_locator (self,profile_icon_locator):
        self.driver.find_element(*myn.profile_icon_locator).click()

    def login_locator(self,login_locator):
        self.driver.find_element(*myn.login_locator).click()

    def mobile_number_locator (self,mobile_number_locator):
        self.driver.find_element(*myn.mobile_number_locator).send_keys(mobile_number_locator )

    def men_locator(self,men_locator):
        self.driver.find_element(*myn.men_locator).click()

    def category_locator(self,category_locator):
        self.driver.find_element(*myn.category_locator).click()

    def category_checkbox(self,category_checkbox):
        self.driver.find_element(*myn.category_checkbox).click()

    def image_locator(self,image_locator):
        self.driver.find_element(*myn.image_locator).click()
