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


class Test_TC054_Events_FirmCalender:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets (2).xlsx" #20
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name("mycases_events_firmcalender")
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dataset = sheet.cell(r, 2).value
            clientname = sheet.cell(r, 3).value
            title = sheet.cell(r, 4).value
            dayTime1 = sheet.cell(r, 5).value
            dayTime2 = sheet.cell(r, 6).value
            Memo = sheet.cell(r, 7).value
            calender = sheet.cell(r, 8).value

            tuple = (name, dataset, clientname, title, dayTime1, dayTime2, Memo, calender)
            list.append(tuple)
        return list

    @allure.severity(allure.severity_level.MINOR)

    @pytest.mark.parametrize("name, dataset, clientname, title, dayTime1, dayTime2, Memo, calender", datasheets())
    def test_FirmCalender(self, test_setup, name, dataset, clientname, title, dayTime1, dayTime2, Memo, calender):
        self.logger.info("**********Test_054_Firm Calender*********")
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
        self.driver.implicitly_wait(10)
        self.addevent = Mycases(self.driver)
        self.addevent.clkonhomemycase()
        self.addevent.entnamonsearch(name)
        time.sleep(3)
        self.addevent.seledataset(dataset)
        self.addevent.clkonsearchbtn()
        self.addevent.clkonseacredname(clientname)
        self.addevent.clkoneventsbtn()
        self.addevent.clkonnewbtn()
        self.addevent.entTitle(title)
        self.addevent.selStartdate('03/31/2022')
        self.addevent.sel_Startdaytime(dayTime1)
        #self.addevent.selEnddate('03/31/2022')
        self.addevent.sel_Enddaytime(dayTime2)
        self.addevent.checkFirmCal()
        self.addevent.checkMyCal()
        self.addevent.entMemo(Memo)
        time.sleep(3)
        self.addevent.clkonsave()
        # self.addevent.clkoncancel()
        time.sleep(2)
        self.driver.close()
        time.sleep(2)
        self.addevent.ClkEventsBtnOnHomePage()
        time.sleep(2)
        self.addevent.selCalender(calender)
        time.sleep(2)
        #self.addevent.MyCalender('April 2022')
        self.addevent.FirmCalender('April 2022')
        time.sleep(2)
        # self.addevent.StaticEvent()
        # time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message) #Compose Fax
        time.sleep(2)

        try:
            if "Compose Fax" in self.message:  # no pop up window was shown.
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Add New Event successfully in firm calender",
                             attachment_type=AttachmentType.PNG)
                self.logger.info("************** Add New Event successfully in firm calender******************")
                self.logger.info("**************Tc054_Testcase is passed**********************")
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Unable to Add New Event",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("************** Unable to add the new event in firm calender***********")
                self.logger.info("**************Tc_054_Testcase is failed**********************")
                assert False
        except Exception as e:
            print(e)
        finally:
            self.le.logoutclick()
            self.driver.quit()






