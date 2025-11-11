import time
import allure
import pytest
from allure_commons.types import AttachmentType
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


@pytest.mark.mon
class Test_Home:
    baseurl = Readdata.applicationurl()
    logger = LogGen.log()

    @allure.severity(allure.severity_level.MINOR)
    def test_le_hometit(self, test_setup):
        self.driver = test_setup
        self.driver.get(self.baseurl)
        self.logger.info("************ Setup Test_le_Home title **************")
        self.logger.info("************test_le_Tc001_hometitle started**************")
        time.sleep(3)
        hometitle = self.driver.title
        try:
            if hometitle == "LegalPlex- Login":  # to check given Url is belongs to the legal plex or not.
                time.sleep(1)
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Home page Title is Found.",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("******** Homepage found *********")
                self.logger.info("*************Home page Title Testcase Passed********************")
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Home page Title is Not Found.",
                              attachment_type=AttachmentType.PNG)
                self.logger.warning("******** Homepage not found *********")
                self.logger.warning("**************Home Page Title Testcase is Failed***********************")
                assert False
        except Exception as msg:
            print(msg)
        finally:
            self.driver.close()




