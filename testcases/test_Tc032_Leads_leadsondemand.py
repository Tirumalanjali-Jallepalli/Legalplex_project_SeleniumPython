import time
import allure
import openpyxl
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
import pytest
from pageobjects.leadondemand import LeadOnDemand
from pageobjects.loginpage import Loginpage
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_leads_Demand:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_LEADSONDEMAND')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            day = sheet.cell(r, 2).value
            tuple = (name, day)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, day", datasheets())
    def test_Leadondemand(self, test_setup, name, day):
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
        self.lead = LeadOnDemand(self.driver)
        self.lead.driver.get(self.leadurl)
        time.sleep(2)
        self.lead.leadondemand()
        time.sleep(2)
        self.lead.drop_dataset_i(name) # select dataset
        time.sleep(2)
        self.lead.drop_fro_i(day)
        time.sleep(2)
        self.lead.check_agree_i()
        time.sleep(2)
        self.lead.clik_o_leds()
        time.sleep(2)
        self.lead.clk_on_confirm()
        time.sleep(4)
        self.message=self.driver.find_element(By.TAG_NAME, "body").text
        #print(self.message)
        try:
            if "Successfully Added Mailer Job." in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(),name="delivery mail success",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********successfully updated Leads on demand*******************")
                self.logger.info("***********TC032_Testcase is Passed***************************")
                time.sleep(2)
                self.le.logoutclick()
            else:
                 allure.attach(self.driver.get_screenshot_as_png(), name="delivery mail Failed",
                                           attachment_type=AttachmentType.PNG)
                 self.logger.info("***********Un-successfully updated Leads on demand*******************")
                 self.logger.info("***********TC032_Testcase is Failed***************************")
                 time.sleep(2)
                 assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()


