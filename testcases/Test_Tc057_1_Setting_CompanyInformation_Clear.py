import time
import allure
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.Companyinformation import company_information
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen


class Test_Company_information:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_COMPANYINFORMATION')
        rows = sheet.max_row
        for r in range(2, rows+1):
            name = sheet.cell(r, 1).value
            address1 = sheet.cell(r, 2).value
            address2 = sheet.cell(r, 3).value
            city = sheet.cell(r, 4).value
            state = sheet.cell(r, 5).value
            zip = int(sheet.cell(r, 6).value)
            country = sheet.cell(r, 7).value
            officenum = int(sheet.cell(r, 8).value)

            tuple = (name, address1, address2, city, state, zip, country, officenum)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, address1, address2, city, state, zip, country, officenum", datasheet())
    @allure.severity(allure.severity_level.CRITICAL)
    def test_CompanyinformationClear(self, test_setup, name, address1, address2, city, state, zip, country, officenum):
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
        self.company = company_information(self.driver)
        self.company.clickonseetingbtn()
        time.sleep(2)
        self.company.clickoncompanyinformationbtn()
        time.sleep(2)
        self.company.entername(name)
        time.sleep(1)
        self.company.enteraddress1(address1)
        time.sleep(1)
        self.company.enteraddress2(address2)
        time.sleep(1)
        self.company.entercity(city)
        time.sleep(1)
        self.company.enterstate(state)
        time.sleep(1)
        self.company.enterzip(zip)
        time.sleep(1)
        self.company.entercountry(country)
        time.sleep(1)
        self.company.enterofficephonenumber(officenum)
        time.sleep(2)
        self.company.clickonclear()
        #self.company.clickonsave()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        print(self.message)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name=" Company Information Cleared Successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Company Information Cleared Successfully *****")
                self.logger.info("*****Tc057_1_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to update company information",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to Clear company information*******************")
                self.logger.info("***********Tc057_1_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()
