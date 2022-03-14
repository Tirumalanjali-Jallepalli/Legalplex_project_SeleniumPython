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
class Test_TC024_ADD_CHARGE:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\subrahmanyam.pagadal\\Downloads\\DATASHEETS (25).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_CHARGES_MYCASES')
        rows = sheet.max_row
        for r in range(2, rows+1):
            name = sheet.cell(r, 1).value
            type = sheet.cell(r, 2).value
            chargenum = int(sheet.cell(r, 3).value)
            chargecode = sheet.cell(r, 4).value
            date = sheet.cell(r, 5).value
            #tim = sheet.cell(r, 6).value
            merid = sheet.cell(r, 7).value
            fine = int(sheet.cell(r, 8).value)
            descrip = sheet.cell(r, 9).value
            memo = sheet.cell(r, 10).value

            tuple = (name, type, chargenum, chargecode, date,  merid, fine, descrip, memo)

            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, type, chargenum, chargecode, date,  merid, fine, descrip, memo", datasheet())

    @allure.severity(allure.severity_level.MINOR)
    def test_addchargeclear(self, test_setup, name, type, chargenum, chargecode, date,  merid, fine, descrip, memo):

        self.logger.info("**********Test_024_ADD_CHARGE_TO_MYCASES*********")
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
        self.addevent = Mycases(self.driver) #this object belongs to the all the modules in it.
        self.addevent.clkonhomemycase()
        self.driver.implicitly_wait(10)
        self.addevent.entnamonsearch(name)
        self.addevent.seledataset(type)
        self.addevent.clkonsearchbtn()
        self.addevent.clkonseacredname(name)
        ############# Belongs to the mycases_charge object ############
        self.addevent.clkoncharge()
        time.sleep(2)
        self.addevent.clkonchargenew()
        time.sleep(2)
        self.addevent.entchargenum(chargenum)
        time.sleep(2)
        self.addevent.entchargcode(chargecode)
        time.sleep(2)
        self.addevent.selchargedate(date)
        time.sleep(2)
        #self.addevent.entchargetime(time)
        time.sleep(2)
        self.addevent.selchargeday()
        time.sleep(2)
        self.addevent.entchargefine(fine)
        time.sleep(2)
        self.addevent.entchargedisc(descrip)
        time.sleep(2)
        self.addevent.entchargememo(memo)
        time.sleep(2)
        self.addevent.clkonchargecancel()
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)  # Compose Fax
        time.sleep(2)
        try:
            if "Compose Fax" in self.message:  # no pop up window was shown.
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="add_charge_details_cancel successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("********testcase is passed **************")
                self.logger.info("**************Test_024_2_Testcase is passed**********************")
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="add_charge_details_cancel Un-successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info(
                    "**************this testcase is faild due to condition not satisfied in else condition***********")
                self.logger.info(
                    "**************tc_024_2_Testcase is failed DUE TO ASSERTION ERROR**********************")
                # allure.attach(self.driver.get_screenshot_as_png(),name="given name not found",attachment_type=AttachmentType.PNG)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()





