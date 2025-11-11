# this is have no page objects page why, because we are reusing the mycontact_newperson.py page object
import time
import allure
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from pageobjects.addcampaign import AddCampaign
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen
from pageobjects.mycontact_newperson import MycontactNewperson


#Need to add the Loggers
class Test_Tc017_2_AddnewPerson:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    leadurl = Readdata.leads()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_ADDPERSON')
        rows = sheet.max_row
        for r in range(2, rows+1):
            fname = sheet.cell(r, 1).value
            lname = sheet.cell(r, 2).value
            email = sheet.cell(r, 3).value
            mounthvalue = sheet.cell(r, 4).value
            dayvalue = int(sheet.cell(r, 5).value)
            yearvalue = int(sheet.cell(r, 6).value)
            value = sheet.cell(r, 7).value
            faxno = int(sheet.cell(r, 8).value)
            drivers = int(sheet.cell(r, 9).value)
            statename = sheet.cell(r, 10).value
            phnum = int(sheet.cell(r, 11).value)
            homephone = int(sheet.cell(r, 12).value)
            workphone = int(sheet.cell(r, 13).value)
            workph2 = int(sheet.cell(r, 14).value)

            tuple = (fname, lname, email, mounthvalue, dayvalue, yearvalue, value, faxno,
                     drivers, statename, phnum, homephone, workphone, workph2)

            list.append(tuple)
        return list

    @pytest.mark.parametrize("fname, lname, email, mounthvalue, dayvalue, yearvalue, value, faxno,"
                             " drivers, statename, phnum, homephone, workphone, workph2", datasheet())
    #@allure.severity(allure.severity_level.CRITICAL)
    def test_addnewperson(self, test_setup, fname, lname, email, mounthvalue, dayvalue, yearvalue, value,
                          faxno, drivers, statename, phnum, homephone, workphone, workph2):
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
        self.adperson = MycontactNewperson(self.driver)
        self.adperson.clkonhomemycontact()
        time.sleep(2)
        self.adperson.clkonnewbutto()
        time.sleep(2)
        self.adperson.clkonaddperson()
        time.sleep(2)
        self.adperson.entfname(fname)
        self.adperson.entlname(lname)
        self.adperson.entemail(email)
        self.adperson.clkonmounth(mounthvalue)
        self.adperson.clkonday(dayvalue)
        self.adperson.clkonyear(yearvalue)
        self.adperson.clkonradiobtn(value)
        self.adperson.entfaxnum(faxno)
        self.adperson.entliscensce(drivers)
        self.adperson.clkonliscencestate(statename)
        self.adperson.entmobilenum(phnum)
        self.adperson.enthomephone(homephone)
        self.adperson.entworkph1(workphone)
        self.adperson.entworkph2(workph2)
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="added person cancel successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***** successfully added new person cancel *****")
                self.logger.info("*****Tc017_2_Testcase is passed*******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to add person cancel",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to add person cancel*******************")
                self.logger.info("***********Tc017_2_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()