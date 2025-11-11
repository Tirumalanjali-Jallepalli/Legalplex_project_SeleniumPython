import time
import allure
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.addcampaign import AddCampaign
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_Tc041_campaignDelete:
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
        sheet = workbook.get_sheet_by_name('LE_CAMPAIGN_DELETE')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            detd= sheet.cell(r, 1).value
            tuple = (detd)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("detd", datasheets())
    @allure.severity(allure.severity_level.MINOR)
    def test_campaign_Delete(self, test_setup, detd):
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
        self.driver.implicitly_wait(5)
        self.campai=AddCampaign(self.driver)
        self.logger.info("******test_Tc041_campaign delete Testcase started **********")
        self.campai.clkonhomelead()
        self.campai.clkonmanage()
        time.sleep(2)
        self.campai.clkdelete()
        time.sleep(2)
        self.campai.entertextfld(detd)
        time.sleep(2)
        self.campai.clkdtd()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Campaign deleted successfully." in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Campaign deleted successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Campaign deleted successfullye*****")
                self.logger.info("*****Tc041_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to delete campaign",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********Campaign name is added Un-successfully*******************")
                self.logger.info("***********Tc041_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()








