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


class Test_PaymentAuthorize:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_PAYMENTAUTHORIZE')
        rows = sheet.max_row
        for r in range(2, rows+1):
            acount2 = sheet.cell(r, 1).value
            login = sheet.cell(r, 2).value
            transaction = int(sheet.cell(r, 3).value)
            merchant = sheet.cell(r, 4).value

            tuple = (acount2, login, transaction, merchant)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("acount2, login, transaction, merchant", datasheet())
    @allure.severity(allure.severity_level.CRITICAL)
    def test_addnewperson(self, test_setup, acount2, login, transaction, merchant):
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
        self.payment.clickauthorized()
        time.sleep(2)
        self.payment.authorizeaccountname(acount2)
        time.sleep(1)
        self.payment.authorizelogin(login)
        time.sleep(1)
        self.payment.authorizetransactionkey(transaction)
        time.sleep(1)
        self.payment.authorizemerchant(merchant)
        time.sleep(1)
        self.payment.clickadd()
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Successfully added Authorize .Net account",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Successfully added Authorize .Net account *****")
                self.logger.info("*****Tc060_2_Testcase is passed*******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to add the Authorize .Net account",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to add the Authorize .Net account *******************")
                self.logger.info("***********Tc060_2_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()