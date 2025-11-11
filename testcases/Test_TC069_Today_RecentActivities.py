import time
import allure
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.recentActivities import recentactivities
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_Recentactivities:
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
        sheet = workbook.get_sheet_by_name('LE_RECENTACTIVITIES')
        rows = sheet.max_row
        for r in range(2, rows+1):
            dataset = sheet.cell(r, 1).value
            dataset2 = sheet.cell(r, 2).value
            dataset3 = sheet.cell(r, 3).value

            tuple = (dataset, dataset2, dataset3)
            list.append(tuple)
        return list
    @pytest.mark.parametrize("dataset, dataset2, dataset3", datasheet())
    def test_recentActivities(self, test_setup, dataset, dataset2, dataset3):
        self.logger.info("******setup Started******")
        self.driver = test_setup
        self.driver.get(self.baseurl)
        time.sleep(2)
        self.logger.info("***********login into Legal plex Webportal**********************")
        self.driver.implicitly_wait(10)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        time.sleep(2)
        self.logger.info("***********Successfully login into Legal plex Webportal**********************")
        self.schedule = recentactivities(self.driver)
        self.schedule.clickonrecent()
        time.sleep(2)
        self.schedule.selectfirst(dataset)
        time.sleep(2)
        self.schedule.selectsecond(dataset2)
        time.sleep(5)
        self.schedule.selectthird(dataset3)
        time.sleep(2)
        self.schedule.clickonsearch()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        time.sleep(2)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Recent activities details shown successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Recent activities details shown successfully *****")
                self.logger.info("*****Tc069_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to show Recent activities details",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to show Recent activities details*******************")
                self.logger.info("***********Tc069_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()




