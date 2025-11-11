import time
import openpyxl
import pytest
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.Addschedulepayment import Addschedule
import allure
from allure_commons.types import AttachmentType

#Need to add the Loggers
class Test_Searchclients:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_SEARCHCLIENTS_MYCASES')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            type = sheet.cell(r, 2).value

            tuple = (name, type)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, type", datasheets())
    def test_search_mycases(self, test_setup, name, type):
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
        self.addsche = Addschedule(self.driver)
        time.sleep(2)
        self.addsche.clkonmycses()
        time.sleep(2)
        self.addsche.entsearname(name)
        time.sleep(2)
        self.addsche.seledataset(type)
        time.sleep(2)
        self.addsche.clkserch()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Search client details successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** successfully search client details *****")
                self.logger.info("*****Tc023_Testcase is passed*******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to search client details",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to search client details*******************")
                self.logger.info("***********Tc023_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()