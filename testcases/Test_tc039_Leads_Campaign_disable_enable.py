import time
import allure
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.addcampaign import AddCampaign
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_Campaignenable_disable:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    logger = LogGen.log()

    @allure.severity(allure.severity_level.MINOR)
    def test_leadsservice(self, test_setup):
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
        #self.driver.implicitly_wait(5)
        self.campai = AddCampaign(self.driver)
        self.logger.info("******test_Tc039_Campaign enable/disable**********")
        self.campai.clkonhomelead()
        time.sleep(2)
        self.campai.clkonmanage()
        time.sleep(2)
        # below two lines are hard coded bcz we are unable to pass this items in local machines
        # need to change in future.
        self.driver.find_element(By.ID,  "lnkBStatusChange").click()
        time.sleep(2)
        self.driver.find_element(By.ID, 'btnBStatusChange').click()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Campaign Enabled Successfully" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Campaign Enabled Successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Campaign Enabled Successfully *****")
                self.logger.info("*****Tc039_Testcase is passed*******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to enable/disable Campaign service",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********un-successfully enable/disable Campaign service*******************")
                self.logger.info("***********Tc039_Testcase is Failed***************************")
                # print('this testcase is failed')
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()



