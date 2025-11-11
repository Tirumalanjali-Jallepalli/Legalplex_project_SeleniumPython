import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.Editperson import EditAddperson
from selenium.webdriver.common.by import By
import allure


class Test_Editperson:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
    #     #source_file = load_workbook("C:\\Users\\subrahmanyam.pagadal\\Downloads\\DATASHEETS (66).xlsx")
    #     #sheet = source_file["LE_EDITADDPERSONDETAIL_CLEAR"]
    #     #wb = openpyxl.load_workbook("C:\\Users\\subrahmanyam.pagadal\\Downloads\\DATASHEETS (66).xlsx")
    #     #wb.get_sheet_by_name('LE_EDITADDPERSONDETAIL_CLEAR')
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_EDITADDPERSON')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dropdown = sheet.cell(r, 2).value
            #names = sheet.cell(r, 3).value
            mobile = int(sheet.cell(r, 4).value)
            fax = sheet.cell(r, 5).value
            tuple = (name, dropdown, mobile, fax)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dropdown,  mobile, fax", datasheets())
    @allure.severity(allure.severity_level.MINOR)
    def test_Editaddperson(self, test_setup, name, dropdown, mobile, fax):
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
        self.edi = EditAddperson(self.driver)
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
        self.edi.clkonnames("TESTFADD TESTLADD")
        time.sleep(2)
        self.edi.clkonedit()
        time.sleep(2)
        self.edi.clkonmobile(mobile)
        time.sleep(2)
        self.edi.clkonfax(fax)
        time.sleep(2)
        #self.edi.clkonsave()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Log out" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Edited addperson details save successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** successfully Edited addperson details save *****")
                self.logger.info("*****Tc021_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to add person clear",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to save Edited addperson details *******************")
                self.logger.info("***********Tc021_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()








