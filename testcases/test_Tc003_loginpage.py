#from allure_commons.types import AttachmentType
from allure_commons.types import AttachmentType

from pageobjects.loginpage import Loginpage
import time
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen
import allure
import pytest


# from allure_commons.types import AttachmentType

class Test_002_login:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()
# @allure.severity(allure.severity_level.CRITICAL)
    def test_Legalplexlogin(self, test_setup):
        self.logger.info("******setup Completed******")
        self.driver = test_setup
        self.driver.get(self.baseurl)
        self.logger.info("*************** URL is Given ***********************")
        self.driver.implicitly_wait(10)
        #time.sleep(1)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        #time.sleep(1)
        self.le.loginclick()
        actual_title = self.driver.title
       # time.sleep(1)
        if actual_title == "LegalPlex- Today":
            assert True
            self.logger.info("***********Login Successfully Completed****************")
            allure.attach(self.driver.get_screenshot_as_png(), name="loginsuccess",
                              attachment_type=AttachmentType.PNG)
            # self.driver.save_screenshot(".\\screenshots" + "\\loginsuccess_page.png")
            self.le.logoutclick()
            self.driver.close()
        else:
             allure.attach(self.driver.get_screenshot_as_png(), name="loginfailed",
                attachment_type=AttachmentType.PNG)
            # self.driver.save_screenshot(".\\screenshots" + "\\loginfail_page.png")
             self.logger.error("**********Login Failed************")
             assert False
             self.driver.close()

