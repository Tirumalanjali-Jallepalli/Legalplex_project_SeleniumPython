import time

from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
import random
import string
import pytest

from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.deliverymail import Deliverymail

import allure

class Test_TC029_Deliverymail:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()
    @allure.severity(allure.severity_level.MINOR)
    def test_deliverymail(self, test_setup,):
        self.logger.info("**********Test_029_searchcase*********")
        self.driver = test_setup
        self.logger.info("********** login into legalplex website started*********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()   #TO GET LOGIN
        time.sleep(2)
        self.logger.info("****************SUCCESSFULLY LOGIN INTO LEGALPLEX WEBPORTAL*******************")
        self.delev=Deliverymail(self.driver)
        self.delev.leabt()
        self.delev.deliverymai()
        self.name=''.join(random.choice(string.ascii_letters) for x in range(8)) # TO GET RANDOM NAME UPTO 8 LETTERS
        self.delev.mailchage(self.name+"@gmail.com")
        time.sleep(2)
        self.delev.clkonupdte()
        self.logger.info("*****************UPDATED DELIVERY MAIL ***************************")
        time.sleep(4)
        self.message=self.driver.find_element(By.TAG_NAME,"body").text
        print(self.message)
        if "Delivery mail Updated successfully." in self.message:
         assert True # TO CHECK GIVEN NAME IS IN WEBPORTAL BODY ITEMS.
         allure.attach(self.driver.get_screenshot_as_png(), name="DELIVERY MAIL CHANGED",
                      attachment_type=AttachmentType.PNG)
         self.logger.info("***************** DELIVERY MAIL IS CHANGED SUCCESSFULLY***************************")
         time.sleep(2)
         self.le.logoutclick()
         self.driver.close()
        else:
            allure.attach(self.driver.get_screenshot_as_png(), name="DELIVERY MAIL NOT CHANGED",
                          attachment_type=AttachmentType.PNG)
            self.logger.info("***************** DELIVERY MAIL IS NOT CHANGED ***************************")
            assert False
            self.driver.close()

