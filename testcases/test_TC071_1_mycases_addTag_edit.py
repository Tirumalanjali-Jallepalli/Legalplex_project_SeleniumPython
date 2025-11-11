import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.mycases_addTagandAttorney import AddTagandAttorney
import allure


class Test_TC071_AddTagEdit:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets.xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('mycases_addTag')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dataset = sheet.cell(r, 2).value
            clientname = sheet.cell(r, 3).value
            tagName = sheet.cell(r, 4).value

            tuple = (name, dataset, clientname, tagName)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dataset, clientname, tagName", datasheet())

    @allure.severity(allure.severity_level.MINOR)
    def test_AddTagEdit(self, test_setup, name, dataset, clientname, tagName):
        self.logger.info("********** Test_071_1_AddTag_Edit *********")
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
        self.add = AddTagandAttorney(self.driver)
        self.driver.implicitly_wait(10)
        self.add.clkonhomemycase()
        self.add.entnamonsearch(name)
        self.add.seledataset(dataset)
        self.add.clkonsearchbtn()
        self.add.clkonseacredname(clientname)
        time.sleep(2)
        self.add.clkonAddTag()
        time.sleep(1)
        self.add.selCaseTag(tagName)
        time.sleep(1)
        self.add.clkOnNewAddTag()
        time.sleep(2)
        self.add.clkDeleteTag()
        time.sleep(2)
        self.add.ClkOnTagClose()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Edit the Tag Successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Sucessfully edit the tag *****")
                self.logger.info("***** Tc071_1_Testcase is passed *******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to edit the tag",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("*********** unable to edit the tag *******************")
                self.logger.info("*********** Tc071_1_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()