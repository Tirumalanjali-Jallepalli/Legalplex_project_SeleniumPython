import time
import allure
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.Companyinformation import company_information
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_INEEDBREAK:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    def test_INeedABreak(self, test_setup):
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
        time.sleep(2)
        self.company = company_information(self.driver)
        self.company.clickonlogoutbtn()
        time.sleep(5)
        self.company.clickonineedbreakbtn()
        time.sleep(5)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Main website" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="I NEED A BREAK",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** I NEED A BREAK *****")
                self.logger.info("*****Tc067_1_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Unable to click I NEED A BREAK",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********Unable to click I NEED A BREAK*******************")
                self.logger.info("***********Tc067_1_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()