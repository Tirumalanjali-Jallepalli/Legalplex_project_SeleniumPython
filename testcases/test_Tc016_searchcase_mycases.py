import time

import pytest
from selenium.webdriver.common.by import By

from pageobjects.loginpage import Loginpage
from pageobjects.searchcase_in_mycontacts import SerachcaseinMycont
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.searchcase import Searchcase
import allure
from allure_commons.types import AttachmentType

class Test_Tc016_search_mycontact:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @allure.severity(allure.severity_level.MINOR)
    def test_search_mycontact(self,test_setup):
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
        self.searmycontact=SerachcaseinMycont(self.driver)
        time.sleep(2)
        self.searmycontact.clkonmycontact()
        time.sleep(2)
        self.searmycontact.entsearname('vijay')
        time.sleep(2)
        self.searmycontact.seledataset('NJ Traffic')
        time.sleep(2)
        self.searmycontact.selecasestatus('Open Case')
        time.sleep(2)
        self.searmycontact.casecreatempname('guntur Dharani')
        time.sleep(2)
        self.searmycontact.clkonalltimedrp('Last 6 Months')
        time.sleep(2)
        self.searmycontact.clkonsave()
        time.sleep(5)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text  #there is no pop window to show testcases is pass or fail.
        print(self.message) # so, here i am statically take one name from list and intentionally Passing Testcase.
         #VIJAY M RAMDEEN
        if "VIJAY M RAMDEEN" in self.message:
            assert True
            allure.attach(self.driver.get_screenshot_as_png(), name="successfully search a case in my cases",
                          attachment_type=AttachmentType.PNG)
            self.logger.info("**** successfully searched a person*****")
            self.logger.info("*****Testcase is passed*******")
            time.sleep(2)
            self.le.logoutclick()
            time.sleep(2)
            self.driver.close()
        else:
            allure.attach(self.driver.get_screenshot_as_png(), name="unable to search case in mycases ",
                          attachment_type=AttachmentType.PNG)
            self.logger.info("***********unable to search*******************")
            self.logger.info("***********Testcase is Failed***************************")
            time.sleep(2)
            assert False
            self.driver.close()







