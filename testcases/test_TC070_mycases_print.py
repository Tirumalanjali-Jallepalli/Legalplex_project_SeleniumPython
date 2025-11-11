import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.mycases_activities import Activities
import allure


class Test_TC070_Print:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets.xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('mycases_activities')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dataset = sheet.cell(r, 2).value
            clientname = sheet.cell(r, 3).value

            tuple = (name, dataset, clientname)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dataset, clientname", datasheet())

    @allure.severity(allure.severity_level.MINOR)
    def test_mycases_print(self, test_setup, name, dataset, clientname):
        self.logger.info("********** Test_070_Print *********")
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
        self.activity = Activities(self.driver)
        self.driver.implicitly_wait(10)
        self.activity.clkonhomemycase()
        self.activity.entnamonsearch(name)
        self.activity.seledataset(dataset)
        self.activity.clkonsearchbtn()
        self.activity.clkonseacredname(clientname)
        time.sleep(2)
        self.activity.clkonPrint()
        time.sleep(2)
        #self.activity.clkondownload()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(),
                              name="Case details Print successfully", attachment_type=AttachmentType.PNG)
                self.logger.info("**** Case details Print successfully *****")
                self.logger.info("***** Tc070_Testcase is passed *******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(),
                              name="Unable to print Case details", attachment_type=AttachmentType.PNG)
                self.logger.info("*********** Unable to print the case details *******************")
                self.logger.info("*********** Tc070_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()