import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.EditBusiness import Editbusiness
from selenium.webdriver.common.by import By
import allure


class Test_Editbusiness:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_EDITADDBUSINESSPLACE')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dropdown = sheet.cell(r, 2).value
            mobile = int(sheet.cell(r, 3).value)
            count = sheet.cell(r, 4).value
            memo = sheet.cell(r, 5).value
            tuple = (name, dropdown, mobile,count, memo)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dropdown,  mobile, count, memo", datasheets())
    @allure.severity(allure.severity_level.MINOR)
    def test_Editaddbusiness(self, test_setup, name, dropdown, mobile, count, memo):
        self.logger.info("******setup Started******")
        self.driver = test_setup
        self.driver.get(self.baseurl)
        time.sleep(5)
        self.logger.info("***********login into Legal plex Webportal**********************")
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(3)
        self.le.loginclick()
        self.logger.info("**************Successfully Login Into Legal plex Webportal*************************")
        time.sleep(2)
        self.edi = Editbusiness(self.driver)
        self.edi.clkmyconts()
        time.sleep(2)
        self.edi.entername(name)
        time.sleep(2)
        self.edi.clkdropdown()
        time.sleep(2)
        self.edi.clickalltime()
        time.sleep(2)
        self.edi.clickonsearchbtn()
        time.sleep(2)
        self.edi.clkonnames("TESTFBUSINESS")
        time.sleep(2)
        self.edi.clkonedit()
        time.sleep(2)
        self.edi.clkonmobile(mobile)
        time.sleep(2)
        self.edi.clkoncountry(count)
        time.sleep(2)
        self.edi.clkonmemo(memo)
        time.sleep(2)
        self.edi.clkonclear()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Log out" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Edited addbusinessplace details clear successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** successfully Edited aaddbusinessplace details clear *****")
                self.logger.info("*****Tc022_1_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to add person clear",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to clear addbusinessplace details *******************")
                self.logger.info("***********Tc022_1_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()








