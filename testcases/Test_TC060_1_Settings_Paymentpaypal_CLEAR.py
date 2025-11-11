import time
import allure
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.Managegateways import Managegateway
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_Paymentpaypal:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_PAYMENTPAYPAL')
        rows = sheet.max_row
        for r in range(2, rows+1):
            acount = sheet.cell(r, 1).value
            username = sheet.cell(r, 2).value
            password = int(sheet.cell(r, 3).value)
            vendor = sheet.cell(r, 4).value

            tuple = (acount, username, password, vendor)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("acount, username, password, vendor", datasheet())
    @allure.severity(allure.severity_level.CRITICAL)
    def test_Paymentpaypal(self, test_setup, acount, username, password, vendor):
        self.logger.info("******setup Started******")
        self.driver = test_setup
        self.driver.get(self.baseurl)
        time.sleep(2)
        self.logger.info("***********login into Legal plex Webportal**********************")
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        time.sleep(2)
        self.logger.info("***********Successfully login into Legal plex Webportal**********************")
        self.payment = Managegateway(self.driver)
        self.payment.clickonseetingbtn()
        time.sleep(2)
        self.payment.clickonmanagepayment()
        time.sleep(2)
        self.payment.clickdropdown()
        time.sleep(2)
        self.payment.clickpaypal()
        time.sleep(2)
        self.payment.enteraccountPaypal(acount)
        time.sleep(1)
        self.payment.enterusername(username)
        time.sleep(1)
        self.payment.enterpassword(password)
        time.sleep(1)
        self.payment.entervendorname(vendor)
        time.sleep(1)
        self.payment.clickclear()
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name=" Successfully clear paypal account",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Successfully cleared paypal account *****")
                self.logger.info("*****Tc060_1_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to add person clear",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to clear paypal account *******************")
                self.logger.info("***********Tc060_1_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()