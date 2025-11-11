import time
import allure
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.Donotmaillist import Donotmaillists
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_Tc066_DoNotMailList:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_DONOTMAILLIST')
        rows = sheet.max_row
        for r in range(2, rows+1):
            fname = sheet.cell(r, 1).value
            lname = sheet.cell(r, 2).value
            address1 = sheet.cell(r, 3).value
            address2 = sheet.cell(r, 4).value
            city = sheet.cell(r, 5).value
            state = sheet.cell(r, 6).value
            zip = int(sheet.cell(r, 7).value)

            tuple = (fname, lname, address1, address2, city, state, zip)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("fname, lname, address1, address2, city, state, zip", datasheet())
    @allure.severity(allure.severity_level.CRITICAL)
    def test_addnewperson(self, test_setup, fname, lname, address1, address2, city, state, zip):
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
        self.donot = Donotmaillists(self.driver)
        self.donot.clickonseetingbtn()
        time.sleep(2)
        self.donot.clickonmanagedodnotmaillist()
        time.sleep(2)
        self.donot.clicknewbtn()
        time.sleep(2)
        self.donot.enterfirstname(fname)
        time.sleep(1)
        self.donot.entersecondname(lname)
        time.sleep(1)
        self.donot.enteraddress1(address1)
        time.sleep(1)
        self.donot.enteraddress2(address2)
        time.sleep(1)
        self.donot.entercity(city)
        time.sleep(1)
        self.donot.enterstate(state)
        time.sleep(1)
        self.donot.enterzip(zip)
        time.sleep(1)
        self.donot.clickonsave()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Successfully added person to Do Not Mail List" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name=" Successfully added person to Do Not Mail List",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Successfully added person to Do Not Mail List *****")
                self.logger.info("*****Tc066_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to add person clear in Do Not Mail List",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to add do not mail listr*******************")
                self.logger.info("***********Tc066_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()
