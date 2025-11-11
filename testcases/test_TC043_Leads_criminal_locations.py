import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.leads_manage import LeadsManage
import allure


class Test_TC072_AddAttorney:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @allure.severity(allure.severity_level.MINOR)
    def test_AddAttorney(self, test_setup):
        self.logger.info("********** Test_043_Locations *********")
        self.driver = test_setup
        self.logger.info("********** login into legalplex website started *********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()  # TO GET LOGIN
        time.sleep(2)
        self.logger.info("****************SUCCESSFULLY LOGIN INTO LEGALPLEX WEBPORTAL*******************")
        self.loc = LeadsManage(self.driver)
        #self.driver.implicitly_wait(10)
        self.loc.clkLeadsbtn()
        time.sleep(2)
        self.loc.clkonManage()
        time.sleep(2)
        self.loc.clkSelectAll()
        time.sleep(2)
        self.loc.clkDeSelectAll()
        time.sleep(2)
        self.loc.clickAtlantic()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Your selection was saved." in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Your selection was saved.",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Your selection was saved. *****")
                self.logger.info("***** Tc043_Testcase is passed *******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Your selection was Failed.",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("*********** Your selection was Failed *******************")
                self.logger.info("*********** Tc043_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.le.logoutclick()
            self.driver.quit()
