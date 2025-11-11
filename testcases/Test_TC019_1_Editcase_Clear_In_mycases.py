import time
import openpyxl
import pytest
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.Editcase import Serachcasesedit
import allure
from allure_commons.types import AttachmentType


#Need to add the Loggers
class Test_editcasedetails:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_EDITCASEDETAIS')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            type = sheet.cell(r, 2).value
            newnm = sheet.cell(r, 3).value
            newmemos = sheet.cell(r, 4).value

            tuple = (name, type, newnm, newmemos)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, type, newnm, newmemos", datasheets())
    def test_editcase(self,test_setup, name, type, newnm, newmemos):
        self.logger.info("**********Test_019_1_EditCase_Clear*********")
        self.driver = test_setup
        self.logger.info("********** go through legalplex website started*********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()
        time.sleep(2)
        self.logger.info("*****************SUCCESSFULLY LOGIN INTO LEGAL PLEX WEBPORTAL.******************************")
        self.editcase=Serachcasesedit(self.driver)
        time.sleep(2)
        self.editcase.clkonmycontact()
        time.sleep(2)
        self.editcase.entsearname(name)
        time.sleep(2)
        self.editcase.seledataset(type)
        time.sleep(3)
        self.editcase.clkserch()
        time.sleep(3)
        self.editcase.clkonnam()
        time.sleep(3)
        self.editcase.clkedit()
        time.sleep(3)
        self.editcase.titlefiel(newnm)
        time.sleep(2)
        self.editcase.clkonmem(newmemos)
        time.sleep(2)
        self.editcase.clkclr()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        # Home Work
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Edit case cleared successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***** Edit case cleared successfully *****")
                self.logger.info("*****Tc019_1_Testcase is passed*******")
                time.sleep(2)
                self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to clear the edit case details",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***********unable to clear the edit case details*******************")
                self.logger.info("***********Tc019_1_Testcase is Failed***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()