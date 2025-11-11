#from allure_commons.types import AttachmentType
from allure_commons.types import AttachmentType
import openpyxl
from pageobjects.loginpage import Loginpage
import time
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen
import allure
import pytest


# from allure_commons.types import AttachmentType
# 2 test data was given from excel sheets(Google sheets)
@pytest.mark.mon
class Test_002_login:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()


    @staticmethod
    def Datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (4).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name("LE_LOGIN")
        rows = sheet.max_row
        #row_count = xlutility.getrowcount(path, "login")
        for r in range(2, rows + 1):
            usernam = sheet.cell(r, 1).value
            passwor = sheet.cell(r, 2).value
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
            time.sleep(1)
            actual_title = self.driver.title
            time.sleep(1)
            try:
                if actual_title == "LegalPlex- Today":
                    assert True
                    allure.attach(self.driver.get_screenshot_as_png(), name="loginsuccess",
                                      attachment_type=AttachmentType.PNG)
                    self.logger.info("***********Login Successfully Completed****************")
                    self.le.logoutclick()
                else:
                     allure.attach(self.driver.get_screenshot_as_png(), name="loginfailed",
                        attachment_type=AttachmentType.PNG)
                     self.logger.error("**********Login Failed************")
                     assert False
            except Exception as e:
                print(e)
            finally:
                self.driver.close()


