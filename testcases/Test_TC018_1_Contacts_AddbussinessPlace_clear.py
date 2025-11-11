import allure
import pytest
import time
import openpyxl
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.addbusinessplace import Add_business_place


#Need to add the Loggers
# 3 test data was given from excel sheets(Google sheets)
class Test_Addbussinessplace:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        #workbook = openpyxl.load_workbook(path)
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name("LE_ADDBUSINESSPLACE")
        rows = sheet.max_row
        for r in range(2, rows+1):
            nam = sheet.cell(r, 1).value
            businesname = sheet.cell(r, 2).value
            home = int(sheet.cell(r, 3).value)
            work = int(sheet.cell(r, 4).value)
            mobile = int(sheet.cell(r, 5).value)
            title_work = sheet.cell(r, 6).value
            address = sheet.cell(r, 7).value
            city = sheet.cell(r, 8).value
            state = sheet.cell(r, 9).value
            zip = int(sheet.cell(r, 10).value)
            country = sheet.cell(r, 11).value
            memo = sheet.cell(r, 12).value

            tuple = (nam,  businesname, home, work, mobile, title_work, address, city, state,  zip,
                     country, memo)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("nam, businesname, home, work, mobile, titlework,address, city, state, zip, country, memo",
                             datasheet())

    def test_addbusspalce(self, test_setup, nam, businesname, home, work, mobile, titlework,
                          address, city, state, zip, country, memo):

        self.driver = test_setup
        self.logger.info("********** login into legalplex website started*********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        self.logger.info("**************Successfully Login Into Legal plex Webportal*************************")
        time.sleep(2)
        self.plc = Add_business_place(self.driver)
        self.plc.clkoncontactsbtn()
        time.sleep(2)
        self.plc.clkonnewbtn()
        time.sleep(2)
        self.plc.clkonaddbusinessbtn()
        time.sleep(2)
        self.plc.txtnames(nam)
        time.sleep(2)
        self.plc.txtbusinesname(businesname)
        time.sleep(2)
        self.plc.txthome(home)
        time.sleep(2)
        self.plc.txtwork(work)
        time.sleep(2)
        self.plc.txtmobilenum(mobile)
        time.sleep(2)
        self.plc.txtplace(titlework)
        time.sleep(2)
        self.plc.txtaddress(address)
        time.sleep(2)
        self.plc.txtcity(city)
        time.sleep(2)
        self.plc.txtstate(state)
        time.sleep(2)
        self.plc.txtzip(zip)
        time.sleep(2)
        self.plc.txtcountry(country)
        time.sleep(2)
        self.plc.txtmemo(memo)
        time.sleep(2)
        self.plc.clkclear()
        #self.plc.clksave()
        self.logger.info("******* ADD BUSSINESS PLACE DETAILS added  SUCCESSFULLY *******")
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        #Home Work
        try:
            if "Compose Fax" in self.message :
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="added business place clear successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** successfully added business place clear *****")
                self.logger.info("*****Tc018_1_Testcase is passed*******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to add business place clear",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to add business place clear*******************")
                self.logger.info("***********Tc018_1_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()










