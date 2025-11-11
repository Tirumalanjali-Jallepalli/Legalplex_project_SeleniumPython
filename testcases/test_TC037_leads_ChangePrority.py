import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.leads_changePriority import Leads_ChangePrority
import allure


class Test_TC037_Leads_ChangePriority:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    # @staticmethod
    # def datasheet():
    #     list = []
    #     path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets (15).xlsx"  #16
    #     workbook = openpyxl.load_workbook(path)
    #     sheet = workbook.get_sheet_by_name('mycases_addAttorn')
    #     rows = sheet.max_row
    #     for r in range(2, rows + 1):
    #         name = sheet.cell(r, 1).value
    #         dataset = sheet.cell(r, 2).value
    #         clientname = sheet.cell(r, 3).value
    #         attornName = sheet.cell(r, 4).value
    #
    #         tuple = (name, dataset, clientname, attornName)
    #         list.append(tuple)
    #     return list
    #
    # @pytest.mark.parametrize("name, dataset, clientname, attornName", datasheet())

    @allure.severity(allure.severity_level.MINOR)
    def test_ChangePrority(self, test_setup):
        self.logger.info("********** Test_043_Locations *********")
        self.driver = test_setup
        self.logger.info("********** login into legalplex website started *********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()  # TO GET LOGIN
        time.sleep(2)
        self.logger.info("****************SUCCESSFULLY LOGIN INTO LEGALPLEX WEBPORTAL*******************")
        self.change = Leads_ChangePrority(self.driver)
        self.driver.implicitly_wait(10)
        self.change.clkLeadsbtn()
        time.sleep(2)
        self.change.clkonManage()
        time.sleep(2)
        self.change.clkonChangePrority()
        time.sleep(2)
        self.change.dragandDrop()
        time.sleep(4)
        self.change.clkChagePriorityClose()
        time.sleep(2)
        self.le.logoutclick()
        time.sleep(2)
        self.driver.close()