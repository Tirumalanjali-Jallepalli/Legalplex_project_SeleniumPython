import time
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.Blocklist import Block_list
import allure
from allure_commons.types import AttachmentType


class Test_Blocklists:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    def test_LeadsBlocklists(self, test_setup):
        self.logger.info("**********Test_045_Leads*********")
        self.driver = test_setup
        self.logger.info("********** go through legalplex website started*********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        time.sleep(2)
        self.logger.info("*************SUCCESSFULLY LOGIN INTO LEGAL PLEX WEBPORTAL.******************************")
        self.vio = Block_list(self.driver)
        time.sleep(2)
        self.vio.clickonLeadsbtn()
        time.sleep(2)
        self.vio.clickonmanagecriminalbtn()
        time.sleep(2)
        self.vio.clickonBlocklist()
        time.sleep(2)
        self.vio.clickonzipcode()
        time.sleep(2)
        self.vio.clickonselectall()
        time.sleep(2)
        self.vio.clickondeselectalla()
        time.sleep(2)
        #self.driver.close()
        self.msg = self.driver.find_element_by_tag_name("body").text
        time.sleep(2)
        try:
            if "Your selection was saved" in self.msg:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Your selection was saved",
                              attachment_type=AttachmentType.PNG)
                # self.driver.save_screenshot(".\\screenshots" + "\\addcasesuccess_page.png")
                self.logger.info("*********Your selection was saved **************")
                self.logger.info("*********Tc045_Testcase passed**************")
                self.le.logoutclick()
                time.sleep(3)
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Your selection was saved",
                              attachment_type=AttachmentType.PNG)
                # self.driver.save_screenshot(".\\screenshots" + "\\addcasefail_page.png")
                self.logger.info("*********Your selection was saved**************")
                self.logger.info("*********Tc045_Testcase failed**************")
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()

