#from allure_commons.types import AttachmentType
from allure_commons.types import AttachmentType
import openpyxl
# import pygsheets
# from oauth2client.service_account import ServiceAccountCredentials
# import gspread
from selenium.webdriver.common.by import By

from pageobjects.loginpage import Loginpage
import time
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen
import allure
#from utilities import xlutility
import pytest


# from allure_commons.types import AttachmentType


# 2 test data was given from excel sheets(Google sheets)

class Test_002_login:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def Datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name("LE_LOGOUT")
        rows = sheet.max_row
        #row_count = xlutility.getrowcount(path, "login")
        for r in range(2, rows + 1):
            usernam = sheet.cell(r, 1).value
            passwor = sheet.cell(r, 2).value
            # username = xlutility.readdata(path, "login", r, 1)
            # password = xlutility.readdata(path, "login", r, 2)
            tuple = (usernam, passwor)
            list.append(tuple)
        return list
        #print(list)

    @pytest.mark.parametrize("usernam,passwor", Datasheets())
    def test_Legalplexlogin(self, test_setup, usernam, passwor):
            self.driver = test_setup
            self.baseurl = Readdata.applicationurl()
            #self.driver.get(self.baseurl)
            self.logger.info("******setup Completed******")
            #self.driver = test_setup
            self.driver.get(self.baseurl)
            #self.logger.info("*************** URL is Given ***********************")
            self.driver.implicitly_wait(3)
            #time.sleep(1)
            self.le = Loginpage(self.driver)
            self.le.setusername(usernam)
            self.le.setpassword(passwor)
            time.sleep(2)
            self.le.loginclick()
            time.sleep(3)
            self.le.logoutclick()
            time.sleep(2)
            self.message = self.driver.find_element(By.TAG_NAME, "body").text
            # print(self.message) #Compose Fax
            time.sleep(2)
            try:
                if "Main website" in self.message:  # no pop up window was shown.
                    assert True
                    allure.attach(self.driver.get_screenshot_as_png(),
                                  name="log out successfully",
                                  attachment_type=AttachmentType.PNG)
                    self.logger.info("***********log out successfully Completed****************")
                    self.logger.info("**************Tc067_Testcase is passed**********************")
                    self.driver.close()
                else:
                    allure.attach(self.driver.get_screenshot_as_png(), name="failed to logout",
                                  attachment_type=AttachmentType.PNG)
                    self.logger.info("*********************log out Failed*********************")
                    self.logger.info("**************Tc_067_Testcase is failed**********************")
                    assert False
            except Exception as e:
                print(e)
            finally:
                #self.le.logoutclick()
                self.driver.quit()



