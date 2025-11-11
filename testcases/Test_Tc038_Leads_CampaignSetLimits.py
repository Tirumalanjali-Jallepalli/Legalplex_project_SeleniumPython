import time
import allure
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.addcampaign import AddCampaign
from pageobjects.campaignsetlimits import CampaignSetlimits
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


# 4 test data was given from excel sheets(Google sheets)
class Test_Tc038_campaignsetlimits:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_SETLIMITS')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            day = int(sheet.cell(r, 1).value)
            week = int(sheet.cell(r, 2).value)
            month = int(sheet.cell(r, 3).value)
            tuple = (day, week, month)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("day, week, month", datasheets())
    @allure.severity(allure.severity_level.MINOR)
    def test_campaign(self, test_setup, day, week, month):
        self.logger.info("******setup Started******")
        self.driver = test_setup
        self.driver.get(self.baseurl)
        time.sleep(3)
        self.logger.info("***********login into Legal plex Webportal**********************")
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        time.sleep(2)
        self.logger.info("***********Successfully login into Legal plex Webportal**********************")
        self.driver.implicitly_wait(5)
        self.campai = AddCampaign(self.driver)
        self.logger.info("******test_Tc038_campaign Set limits Testcase started **********")
        self.campai.clkonhomelead()
        self.campai.clkonmanage()
        time.sleep(2)
        self.camsetlimits=CampaignSetlimits(self.driver)
        self.camsetlimits.clkonsetlimits()
        time.sleep(2)
        self.camsetlimits.entleadsperday(day)
        time.sleep(2)
        self.camsetlimits.entleadsperweek(week)
        time.sleep(2)
        self.camsetlimits.entleadspermouth(month)
        time.sleep(2)
        self.camsetlimits.clkonsave()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        #print(self.message)
        try:
            if "Successfully updated batch limits details." in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="campaignsetlimits added  successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** successfully added campaign Setlimits *****")
                self.logger.info("*****TC038_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to add Campaignsetlimits",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to add campaign setlimits*******************")
                self.logger.info("***********TC038_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()



