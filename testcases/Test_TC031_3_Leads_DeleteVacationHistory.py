import time
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.vaccation_schedular import Vaccationschedular
import allure


class Test_Delete_Vacationsche:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @allure.severity(allure.severity_level.MINOR)
    def test_Delete_vacationschedular(self, test_setup):
        self.logger.info("**********Test_031_3_Delete Vacation scheduler*********")
        self.driver = test_setup
        self.logger.info("********** login into legalplex website started*********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()  # TO GET LOGIN
        time.sleep(2)
        self.logger.info("****************SUCCESSFULLY LOGIN INTO LEGALPLEX WEBPORTAL*******************")
        self.vaccation=Vaccationschedular(self.driver)
        self.vaccation.clkonhomeleads()
        time.sleep(2)
        self.vaccation.clkonbtnvaccation()
        time.sleep(2)
        self.vaccation.clkondeletebtn() ########Failed to delete vacation scheduler.
        time.sleep(2)
        self.vaccation.clickonyesbtn()
        time.sleep(2)
        #self.driver.close()
        self.msg = self.driver.find_element_by_tag_name("body").text
        # print(self.msg)
        try:
            if "succesfully deleted vacation scheduler" in self.msg:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="succesfully deleted vacation scheduler",
                              attachment_type=AttachmentType.PNG)
                # self.driver.save_screenshot(".\\screenshots" + "\\addcasesuccess_page.png")
                self.logger.info("*********succesfully deleted vacation scheduler **************")
                self.logger.info("*********Tc031_3_Testcase passed**************")
                # self.le.logoutclick()
                # time.sleep(1)
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Failed to delete vacation scheduler",
                              attachment_type=AttachmentType.PNG)
                # self.driver.save_screenshot(".\\screenshots" + "\\addcasefail_page.png")
                self.logger.info("*********Failed to delete vacation scheduler**************")
                self.logger.info("*********Tc031_3_Testcase failed**************")
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()
