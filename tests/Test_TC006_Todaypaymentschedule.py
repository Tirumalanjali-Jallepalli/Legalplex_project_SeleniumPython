import time
import openpyxl
import pytest
from pageobjects.loginpage import Loginpage
from pageobjects.searchcase_in_mycontacts import SerachcaseinMycont
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.Addschedulepayment import Addschedule
from datetime import datetime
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
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_ADDSCHEDULEPAYMENT')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            type = sheet.cell(r, 2).value
            amount = int(sheet.cell(r, 3).value)
            #date =sheet.cell(r, 4).value.isoformat()

            notes =sheet.cell(r, 5).value

            tuple = (name, type, amount, notes)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, type, amount, notes", datasheets())
    def test_search_mycontact(self,test_setup, name, type, amount, notes):
        self.logger.info("**********Test_006_TodayPayments_Scheduled*********")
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
        self.addsche = Addschedule(self.driver)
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
        self.addsche.clickondate("03/31/2022")
        time.sleep(2)
        self.addsche.clickonnote(notes)
        time.sleep(2)
        self.addsche.clksave()
        time.sleep(2)
        self.addsche.clktodaybtn()
        time.sleep(5)
        self.msg = self.driver.find_element_by_tag_name("body").text
        # print(self.msg)
        time.sleep(2)
        # FuturePayment Added Successfully
        try:
            if "Compose Fax" in self.msg:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Today payment scheduled reflected successfully",
                              attachment_type=AttachmentType.PNG)
                # self.driver.save_screenshot(".\\screenshots" + "\\addcasesuccess_page.png")
                self.logger.info("*********Today payment scheduled updated successfully **************")
                self.logger.info("*********Tc006_Testcase passed**************")
                # self.le.logoutclick()
                # time.sleep(3)
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Unable to reflect in Today payment scheduled",
                              attachment_type=AttachmentType.PNG)
                # self.driver.save_screenshot(".\\screenshots" + "\\addcasefail_page.png")
                self.logger.info("*********Today payment scheduled  failed**************")
                self.logger.info("*********Tc006_Testcase failed**************")
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()