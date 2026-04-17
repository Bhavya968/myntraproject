from POM.login_page import Myntra_login_page
from generic_utilities.excel_data import read_data_excel
from time import sleep
mobile_number= read_data_excel()
def test_execution(setup):
    mythra_page = Myntra_login_page(setup)
    mythra_page.profile_icon_locator()
    sleep(2)
    mythra_page.login_locator()
    sleep(2)
    mythra_page.mobile_number_locator(mobile_number)
    sleep(2)
    mythra_page.men_locator()
    sleep(2)
    mythra_page.category_locator()
    sleep(2)
    mythra_page.category_checkbox()
    sleep(2)
    mythra_page.image_locator()
    sleep(2)


