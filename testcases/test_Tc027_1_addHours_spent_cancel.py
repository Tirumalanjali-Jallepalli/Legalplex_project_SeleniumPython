import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.mycaes_addHours import AddHours
import allure


class Test_TC027_1_AddHours_cancel:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets.xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('add_hours_spent')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dataset = sheet.cell(r, 2).value
            clientname = sheet.cell(r, 3).value
            #startDate = sheet.cell(r, 4).value
            startMeri = sheet.cell(r, 4).value
            #endDate = sheet.cell(r, 6).value
            endMeri = sheet.cell(r, 5).value

            tuple = (name, dataset, clientname, startMeri, endMeri)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dataset, clientname, startMeri, endMeri", datasheet())

    @allure.severity(allure.severity_level.MINOR)
    def test_addhours_cancel(self, test_setup, name, dataset, clientname, startMeri, endMeri):
        self.logger.info("**********Test_027_addHoursSpent_save*********")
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
        self.hours = AddHours(self.driver)
        self.hours.clkonhomemycase()
        self.driver.implicitly_wait(10)
        self.hours.entnamonsearch(name)
        self.hours.seledataset(dataset)
        self.hours.clkonsearchbtn()
        self.hours.clkonseacredname(clientname)
        time.sleep(2)
        self.hours.clkonhourssbtn()
        self.hours.clkonnewbtn()
        time.sleep(2)
        self.hours.selstartdate('03/23/2022')
        #self.hours.sel_start_meridiem('0300')
        self.hours.sel_start_meridiem(startMeri)
        time.sleep(2)
        self.hours.selenddate('03/23/2022')
        #self.hours.sel_end_meridiem('0200')
        self.hours.sel_end_meridiem(endMeri)
        #self.hours.clkOnSpentHours_Save()
        self.hours.clkOnSpentHours_Cancel()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(),
                              name="New hours spent Cancel successfully", attachment_type=AttachmentType.PNG)
                self.logger.info("**** New hours spent Cancel successfully *****")
                self.logger.info("***** Tc027_1_Testcase is passed *******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(),
                              name="Failed while cancel the new hours spent", attachment_type=AttachmentType.PNG)
                self.logger.info("*********** Failed while cancel the new hours spent *******************")
                self.logger.info("*********** Tc027_1_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()
