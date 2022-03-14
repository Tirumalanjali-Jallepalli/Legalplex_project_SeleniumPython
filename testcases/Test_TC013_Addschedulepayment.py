import time
import openpyxl
import pytest
from pageobjects.loginpage import Loginpage
from pageobjects.searchcase_in_mycontacts import SerachcaseinMycont
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.Addschedulepayment import Addschedule
import allure
from allure_commons.types import AttachmentType

class Test_addschedulepay:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\Googlesheets (9).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('add_shedule')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            type = sheet.cell(r, 2).value
            amount = sheet.cell(r, 3).value
            #date = sheet.cell(r, 4).value
            notes =sheet.cell(r, 5).value

            tuple = (name, type, amount, notes)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, type, amount, notes", datasheets())
    def test_search_mycontact(self,test_setup, name, type, amount, notes):
        self.logger.info("**********Test_008_searchcase*********")
        self.driver = test_setup
        self.logger.info("********** go through legalplex website started*********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        time.sleep(2)
        self.logger.info("*****************SUCCESSFULLY LOGIN INTO LEGAL PLEX WEBPORTAL.******************************")
        self.addsche=Addschedule(self.driver)
        time.sleep(2)
        self.addsche.clkonmycses()
        time.sleep(2)
        self.addsche.entsearname(name)
        time.sleep(2)
        self.addsche.seledataset(type)
        time.sleep(3)
        self.addsche.clkserch()
        time.sleep(3)
        self.addsche.clkonnam()
        time.sleep(3)
        self.addsche.clkonnpay()
        time.sleep(2)
        self.addsche.clickonnew()
        time.sleep(2)
        self.addsche.clickonamt(amount)
        time.sleep(2)
        #self.addsche.clickondate()
        #time.sleep(2)
        self.addsche.clickonnote(notes)
        time.sleep(2)
        self.addsche.clksave()
        time.sleep(2)
        self.driver.close()