import time
import allure
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.Schedulelist import schedulepayment
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_SchedulepaymentsList:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_SCHEDULEPAYMENTLIST')
        rows = sheet.max_row
        for r in range(2, rows+1):
            name = sheet.cell(r, 1).value

            tuple = (name)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name",  datasheet())
    def test_SchedulePaymentsList(self, test_setup, name):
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
        self.schedule = schedulepayment(self.driver)
        self.schedule.clkschedulebtn()
        time.sleep(2)
        self.schedule.selectnam(name)
        time.sleep(2)
        #self.driver.close()
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        time.sleep(2)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Schedule payments details shown successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Schedule payments details shown successfully *****")
                self.logger.info("*****Tc068_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to show the Schedule payments details",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to show the Schedule payments details*******************")
                self.logger.info("***********Tc068_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()




