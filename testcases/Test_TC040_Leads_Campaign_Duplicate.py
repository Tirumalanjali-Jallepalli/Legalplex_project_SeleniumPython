import time
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.Duplicate import Duplicates
import allure
from allure_commons.types import AttachmentType


class Test_Duplicate:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    def test_Duplicatre(self, test_setup):
        self.logger.info("**********Test_040_Leads_Duplicate*********")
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
        self.duplicate = Duplicates(self.driver)
        time.sleep(2)
        self.duplicate.clickonLeadsbtn()
        time.sleep(2)
        self.duplicate.clickonmanagecriminalbtn()
        time.sleep(2)
        self.duplicate.clickonDuplicatebtn()
        time.sleep(2)
        self.duplicate.EnterDuplicatename()
        time.sleep(2)
        self.duplicate.clickonsave()
        time.sleep(5)
        #self.driver.close()
        self.msg = self.driver.find_element_by_tag_name("body").text
        time.sleep(2)
        try:
            if "The selected campaign has been duplicated successfully." in self.msg:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(),
                              name="The selected campaign has been duplicated successfully.",
                              attachment_type=AttachmentType.PNG)
                # self.driver.save_screenshot(".\\screenshots" + "\\addcasesuccess_page.png")
                self.logger.info("*********The selected campaign has been duplicated successfully. **************")
                self.logger.info("*********Tc040_Testcase passed**************")
                self.le.logoutclick()
                time.sleep(3)

            else:
                allure.attach(self.driver.get_screenshot_as_png(),
                              name="The selected campaign has been not duplicated successfully.",
                              attachment_type=AttachmentType.PNG)
                # self.driver.save_screenshot(".\\screenshots" + "\\addcasefail_page.png")
                self.logger.info("*********The selected campaign has been not duplicated successfully.**************")
                self.logger.info("*********Tc040_Testcase failed**************")
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()

