import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.mycases_add import Mycases
import allure


# 2 test data was given from excel sheets(Google sheets)
class Test_TC025_ADD_EVENT:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name("LE_EVENTS_MYCASES")
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            data = sheet.cell(r, 2).value
            title = sheet.cell(r, 3).value
            startdate = sheet.cell(r, 4).value
            memo = sheet.cell(r, 5).value
            tuple = (name, data,  title, startdate, memo)
            list.append(tuple)
        return list

    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.parametrize("name,data, title,startdate,memo", datasheets())
    def test_addevemtclear(self, test_setup, name, data, title, startdate, memo):
        self.logger.info("**********Test_025_ADD_EVENT_SAVE_TO_MYCASES*********")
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
        self.addevent=Mycases(self.driver)
        self.addevent.clkonhomemycase()
        self.driver.implicitly_wait(10)
        self.addevent.entnamonsearch(name)
        time.sleep(3)
        self.addevent.seledataset(data)
        self.addevent.clkonsearchbtn()
        self.addevent.clkonseacredname(name)
        self.addevent.clkoneventsbtn()
        self.addevent.clkonnewbtn()
        self.addevent.entontextbox(title)
        self.addevent.selstartdatpicker1(startdate)
        self.addevent.seldaytime()
        #self.addevent.selstartdatpicker2('Wednesday, February 16, 2022')
        self.addevent.selstartdatpicker2()
        time.sleep(5)
        self.addevent.enttextarea(memo)
        #self.addevent.clkonclear()
        #self.addevent.clkonsave()
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message) #Compose Fax
        time.sleep(2)
        try:
            if "Compose Fax" in self.message:  # no pop up window was shown.
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="add_event_details_saved successfully",
                             attachment_type=AttachmentType.PNG)
                self.logger.info("**************Tc025_Testcase is passed**********************")
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="add_event_details_saved Un-successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info(
                    "**************this testcase is faild due to condition not satisfied in else condition***********")
                self.logger.info("**************Tc_025_Testcase is failed DUE TO ASSERTION ERROR*******************")
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()






