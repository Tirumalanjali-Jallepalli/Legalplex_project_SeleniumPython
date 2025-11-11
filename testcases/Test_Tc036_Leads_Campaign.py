import time
import allure
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.addcampaign import AddCampaign
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_Tc036_campaign:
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
        time.sleep(2)
        self.logger.info("***********login into Legal plex Webportal**********************")
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        time.sleep(2)
        self.logger.info("***********Successfully login into Legal plex Webportal**********************")
        self.driver.implicitly_wait(10)
        self.campai=AddCampaign(self.driver)
        self.logger.info("******test_Tc036_campaign Testcase started **********")
        self.campai.clkonhomelead()
        self.campai.clkonmanage()
        time.sleep(3)
        self.campai.clkonnewcampaign()
        time.sleep(3)
        self.campai.entcampaignnam()
        time.sleep(3)
        self.campai.campaignsav()
        time.sleep(3)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Campaign added successfully." in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="added campaign successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** successfully added campaign name*****")
                self.logger.info("*****TC036_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to add campaignname",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********Campaign name is added Un-successfully*******************")
                self.logger.info("***********TC036_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.close()