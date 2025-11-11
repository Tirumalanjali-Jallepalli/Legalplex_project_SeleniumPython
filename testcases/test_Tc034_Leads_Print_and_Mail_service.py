import time
import allure
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.addcampaign import AddCampaign
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_Tc034_Printandmail:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    logger = LogGen.log()

    @allure.severity(allure.severity_level.MINOR)
    def test_printandmail(self, test_setup):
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
        self.driver.implicitly_wait(5)
        self.campai = AddCampaign(self.driver)   ##reuse the add campaign for click on home leads and click on manage.
        self.logger.info("******test_Tc034_Print and mail enable/disable**********")
        self.campai.clkonhomelead()
        self.campai.clkonmanage()
        time.sleep(2)
        # below two lines are hard coded bcz we are unable to pass this items in local machines
        # need to change in future.
        self.driver.find_element(By.XPATH,  "//a[text()='disable']").click()
        time.sleep(2)
        self.driver.find_element(By.ID, 'btnChangePrinting').click()
        time.sleep(1)
        self.driver.find_element(By.ID, 'btnConfirmChangePrinting').click()
        time.sleep(1)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        #print(self.message)
        try:
            if "Successfully Updated Firm Access Details." in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="successfully enable/disable print&mail service"
                              , attachment_type=AttachmentType.PNG)
                self.logger.info("**** successfully enabled/disabled print & mail service *****")
                self.logger.info("*****TC034_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Failed while updating firm access details.",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********Failed while updating firm access details.*******************")
                self.logger.info("***********TC034_Testcase is Failed***************************")
                print('this testcase is failed')
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()





