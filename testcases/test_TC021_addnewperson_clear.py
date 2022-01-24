# this is have no page objects page why, because we are reusing the mycontact_newperson.py page object
import time
import allure
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.addcampaign import AddCampaign
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen
from pageobjects.mycontact_newperson import MycontactNewperson


class Test_Tc021_personclear:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    logger = LogGen.log()
    def test_personclear(self,test_setup):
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
        self.adperson = MycontactNewperson(self.driver)
        time.sleep(2)
        self.adperson.clkonhomemycontact()
        time.sleep(2)
        self.adperson.clkonnewbutto()
        time.sleep(2)
        self.adperson.clkonaddperson()
        time.sleep(2)
        self.adperson.entfname('testfirstname2')
        self.adperson.entlname('testlastname2')
        self.adperson.entemail()
        self.adperson.clkonmounth('April')
        self.adperson.clkonday('20')
        self.adperson.clkonyear('1996')
        self.adperson.clkonradiobtn('Male')
        self.adperson.entfaxnum('12547896')
        self.adperson.entliscensce('1478536')
        self.adperson.clkonliscencestate('Alabama')
        self.adperson.entmobilenum('123456789')
        self.adperson.enthomephone('987654123')
        self.adperson.entworkph1('8794561230')
        self.adperson.entworkph2('5478941')
        time.sleep(5)
        self.adperson.clkonclear()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        print(self.message)
        if "Select State" in self.message:       #intentionally passing Testcase, why bcz there is no pop msg to confirm clear details.
            assert True
            allure.attach(self.driver.get_screenshot_as_png(), name="person data cleared successfully",
                          attachment_type=AttachmentType.PNG)
            self.logger.info("**** successfully clear person details *****")
            self.logger.info("*****Testcase is passed*******")
            time.sleep(2)
            self.le.logoutclick()
            self.driver.close()
        else:
            allure.attach(self.driver.get_screenshot_as_png(), name="unable to clear person details ",
                          attachment_type=AttachmentType.PNG)
            self.logger.info("***********unable to clear person details *******************")
            self.logger.info("***********Testcase is Failed***************************")
            time.sleep(2)
            assert False
            self.driver.close()




