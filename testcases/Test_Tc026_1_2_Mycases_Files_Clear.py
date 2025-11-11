import time
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.mycases_add import Mycases
import allure


class Test_TC026_1_2_file_clear:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @allure.severity(allure.severity_level.MINOR)
    def test_fileclear(self, test_setup):
        self.logger.info("**********Test_026_1_2_file_clear*********")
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
        self.addefiledetails = Mycases(self.driver)
        self.addefiledetails.clkonhomemycase()
        self.driver.implicitly_wait(10)
        self.addefiledetails.entnamonsearch('TEST31 TESTL31')
        self.addefiledetails.seledataset('My Clients')
        self.addefiledetails.clkonsearchbtn()
        self.addefiledetails.clkonseacredname('TEST31 TESTL31')
        time.sleep(5)
        self.addefiledetails.clkonmemosNfiles()
        self.addefiledetails.clkonfilenewbtn()
        self.addefiledetails.entfiletitle('This is file title')
        self.addefiledetails.selaccesslevel('3')   # to select value in dropdown we have to give index number
        self.addefiledetails.uploadfile('C:/Users/subrahmanyam.pagadal/Downloads/_Python topics day wise_-.pdf')
        time.sleep(3)
        self.addefiledetails.fileclear()
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        #print(self.message)
        #Compose Fax
        try:
            if "Compose Fax" in self.message:    ###
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="successfully clear the added files",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("********successfully clear the added files**************")
                self.logger.info("**************Test_026_1_2Testcase is passed**********************")
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Unable to clear the added files",
                              attachment_type=AttachmentType.PNG)
                self.logger.info(
                    "**************Unable to clear the added files***********")
                self.logger.info("**************Tc_026_1_2_Testcase is failed DUE TO ASSERTION ERROR****************")
                assert False
        except Exception as e:
            print(e)
        finally:
            time.sleep(5)
            self.driver.quit()
        #self.addefiledetails.fileclear()
        #self.addefiledetails.filesave()


        #time.sleep(2)
        #self.addefiledetails.filecancel()
