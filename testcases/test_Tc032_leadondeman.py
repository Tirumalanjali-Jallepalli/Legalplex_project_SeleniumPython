import time

import allure
from selenium.webdriver.common.by import By
#from allure_commons.types import AttachmentType

import pytest
from selenium import webdriver
from pageobjects.leadondemand import LeadOnDemand
from pageobjects.loginpage import Loginpage
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen

'''
class Lead:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    loggen = LogGen()


def test_leadonde(self, test_setup):
     self.driver = test_setup
       self.loggen.info("**********Testcase started*************")
      self.driver.get(self.baseurl)
      self.le = Loginpage(self.driver)
      self.le.setusername(self.username)
      self.le.setpassword(self.password)
      self.le.loginclick()
      time.sleep(2)
      self.lead = LeadOnDemand(self.driver)
      self.driver.get(self.leadurl)
      time.sleep(5)
      self.lead.leadondemand()
      self.lead.drop_dataset_id('NJ Small Claims')
      '''


class Test_lea:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    logger = LogGen.log()

    def test_Leadman(self, test_setup):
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
        self.lead = LeadOnDemand(self.driver)
        self.lead.driver.get(self.leadurl)
        time.sleep(2)
        self.lead.leadondemand()
        self.lead.drop_dataset_i('PA - Traffic, DUI, Criminal') # select dataset
        time.sleep(2)
        self.lead.drop_fro_i("5 days")
        self.lead.check_agree_i()
        time.sleep(2)
        self.lead.clik_o_leds()
        time.sleep(3)
        self.lead.clk_on_confirm()
        time.sleep(3)
        self.message=self.driver.find_element(By.TAG_NAME, "body").text
        print(self.message)
        if "Successfully Added Mailer Job." in self.message:
            assert True
            #allure.attach(self.driver.get_screenshot_as_png(),name="delivery mail success",attachment_type=AttachmentType.PNG)
            self.logger.info("***********successfully updated Leads on demand*******************")
            self.logger.info("***********Testcase is Passed***************************")
            time.sleep(2)
            self.le.logoutclick()
        else:
            #allure.attach(self.driver.get_screenshot_as_png(), name="delivery mail success",
             #             attachment_type=AttachmentType.PNG)
            self.logger.info("***********successfully updated Leads on demand*******************")
            self.logger.info("***********Testcase is Passed***************************")
            time.sleep(2)
            assert False
        self.driver.close()

       #self.driver.switch_to.alert.accept()
        #self.driver.default_content()


