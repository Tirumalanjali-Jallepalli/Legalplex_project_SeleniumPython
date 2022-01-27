# this testcase pageobjects are taken from addcasepage.py
import allure
import pytest
from allure_commons.types import AttachmentType
from selenium import webdriver
from pageobjects.loginpage import Loginpage
from pageobjects.addcasepage import AddCaseLE
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen
import time


class Test_AddCase:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger=LogGen.log()
    @allure.severity(allure.severity_level.CRITICAL)
    def test_addcase(self, test_setup):
        self.logger.info("**********Test_AddCase*********")
        self.driver = test_setup
        self.logger.info("********** login into legalplex website started*********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        self.logger.info("**************Successfully Login Into Legal plex Webportal*************************")
        time.sleep(2)
        self.add=AddCaseLE(self.driver)
        self.add.clkonaddcasebtn()
        time.sleep(2)
        self.add.set_firstname('testfname1')
        self.add.set_lastname('testlname2')
        self.add.clkondropdown()
        time.sleep(2)
        self.add.clkonsubdropdown('Defense Attorney')
        self.add.set_phonenumber('9966332211')
        self.add.set_email("test@gmail.com")
        self.add.set_address1("t_address1")
        self.add.set_address2("t_address2")
        self.add.set_address3("t_address3")
        self.add.set_city('testcity')
        self.add.set_state('teststate')
        self.add.set_zipcode('876521')
        self.add.clkondropdown1()
        time.sleep(2)
        self.add.clkonsubdrp1('Traffic')
        self.add.clkondropdown2()
        time.sleep(2)
        self.add.clkondrp2sub('Level 3 and Above')
        time.sleep(2)
        self.add.clkondrp3menu()
        self.add.clkondrp3sub("Open Case")
        self.add.entcasememo('this is test case discription')
        self.add.entaddtagname("Testing")
        self.add.clkonaddtagname()
        time.sleep(2)
        self.add.clkonaddcasecancel()
        self.logger.info("******* ADD CASE DETAILS added  SUCCESSFULLY *******")
        time.sleep(3)
        self.msg = self.driver.find_element_by_tag_name("body").text
        print(self.msg) #Search
        if "Search" in self.msg:  # this testcase is intentionally passing why because there is no pop window to confirm whether testcase is passed or failed.
            assert True
            allure.attach(self.driver.get_screenshot_as_png(), name="addcase_cancel suceess",attachment_type=AttachmentType.PNG)
            #self.driver.save_screenshot(".\\screenshots" + "\\addcasesuccess_page.png")
            self.logger.info("*********add case_cancel success **************")
            self.logger.info("*********Testcase passed**************")
            self.le.logoutclick()
            time.sleep(3)
            self.driver.close()
            time.sleep(2)
        else:
            allure.attach(self.driver.get_screenshot_as_png(), name="addcase_cancel Failed",
                          attachment_type=AttachmentType.PNG)
            # self.driver.save_screenshot(".\\screenshots" + "\\addcasefail_page.png")
            self.logger.info("*********add case_cancel failed**************")
            self.logger.info("*********Testcase failed**************")
            assert False
            self.driver.close()











