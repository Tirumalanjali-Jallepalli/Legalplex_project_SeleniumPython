import time
import allure
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.addcampaign import AddCampaign
from pageobjects.campaignsetlimits import CampaignSetlimits
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen



class Test_Tc038_campaignsetlimits:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    logger = LogGen.log()

    @allure.severity(allure.severity_level.MINOR)
    def test_campaign(self, test_setup):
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
        time.sleep(2)
        self.logger.info("***********Successfully login into Legal plex Webportal**********************")
        self.driver.implicitly_wait(5)
        self.campai = AddCampaign(self.driver)
        self.logger.info("******test_Tc038_campaign Testcase started **********")
        self.campai.clkonhomelead()
        self.campai.clkonmanage()
        time.sleep(2)
        self.camsetlimits=CampaignSetlimits(self.driver)
        self.camsetlimits.clkonsetlimits()
        time.sleep(2)
        self.camsetlimits.entleadsperday(500)
        time.sleep(2)
        self.camsetlimits.entleadsperweek(5000)
        time.sleep(2)
        self.camsetlimits.entleadspermouth(50000)
        time.sleep(2)
        self.camsetlimits.clkonsave()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        print(self.message)
        if "Successfully updated batch limits details." in self.message:
            assert True
            allure.attach(self.driver.get_screenshot_as_png(), name="campaignsetlimits added  successfully",
                          attachment_type=AttachmentType.PNG)
            self.logger.info("**** successfully added campaign Setlimits *****")
            self.logger.info("*****Testcase is passed*******")
            time.sleep(2)
            self.le.logoutclick()
            self.driver.close()

        else:
            allure.attach(self.driver.get_screenshot_as_png(), name="unable to add Campaignsetlimits",
                          attachment_type=AttachmentType.PNG)
            self.logger.info("***********unable to add campaign setlimits*******************")
            self.logger.info("***********Testcase is Failed***************************")
            time.sleep(2)
            assert False
            self.driver.close()


