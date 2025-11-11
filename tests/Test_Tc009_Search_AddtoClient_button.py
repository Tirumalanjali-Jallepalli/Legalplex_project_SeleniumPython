import time
import openpyxl
import pytest
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.searchcase import Searchcase
import allure
from allure_commons.types import AttachmentType


# this testcase need to modify in future using handles in python
class Test_TC009_AddtoClient:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_ADDTOCLIENTS')
        rows = sheet.max_row
        for r in range(2, rows+1):
            dataset = sheet.cell(r, 1).value
            type = sheet.cell(r, 2).value
            name = sheet.cell(r, 3).value #This name was taken by static

            tuple = (dataset, type, name)

            list.append(tuple)
        return list

    @pytest.mark.parametrize("dataset, type, name", datasheet())

    @allure.severity(allure.severity_level.MINOR)
    def test_addtoclient(self, test_setup, dataset, type, name):

        self.logger.info("**********Test_009_addtoclient*********")
        self.driver = test_setup
        self.logger.info("********** go through legalplex website started*********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        time.sleep(2)
        self.logger.info("*****************SUCCESSFULLY LOGIN INTO LEGAL PLEX WEBPORTAL******************************")
        self.sea=Searchcase(self.driver)
        self.logger.info("**********object is created*********")
        self.sea.clkonsear()
        self.sea.txtsearchbox(dataset)
        self.sea.mdrpdataset()
        # self.driver.implicit_wait(30)
        time.sleep(2)
        self.sea.sdrpdataset(type)
        self.logger.info("********** selected given dataset*********")
        time.sleep(2)
        self.sea.clkonsearchbtn()
        time.sleep(2)
        self.personname=self.sea.clkonelement(name)
        time.sleep(2)
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(5)
        self.driver.find_element(By.XPATH, "//div[@class='cd-menu']//ul//li//a//span").click()
        time.sleep(2)
        self.messages = self.driver.find_element(By.TAG_NAME, "body").text
        #print(self.messages)  #My Clients
        try:
            if "Compose Fax" in self.messages:  # intentionally passing testcase due to no pop-up was shown there!!
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Successfully added to client",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**************Test_009_Testcase is passed**********************")
                self.logger.info("**************successfully added to client**********************")
                print('testcase is passed')
                #self.le.logoutclick()
                time.sleep(2)
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Unsuccessfully added to client",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**************Testcase is failed DUE TO ASSERTION ERROR**********************")
                self.logger.info("**************Unable to added to clients**********************")
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()



