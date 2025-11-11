import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.mycases_AddMemos import Mycases_AddMemos
import allure


class Test_TC026_3_1_Mycases_AddMemos:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets.xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('addmemo')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dataset = sheet.cell(r, 2).value
            clientname = sheet.cell(r, 3).value
            level = sheet.cell(r, 4).value
            MemoText = sheet.cell(r, 5).value

            tuple = (name, dataset, clientname, level, MemoText)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dataset, clientname, level, MemoText", datasheet())

    @allure.severity(allure.severity_level.MINOR)
    def test_addMemo(self, test_setup, name, dataset, clientname, level, MemoText):
        self.logger.info("**********Test_026_3_1_AddMemo save*********")
        self.driver = test_setup
        self.logger.info("********** login into legalplex website started*********")
        self.driver.get(self.baseurl)
        self.driver.implicitly_wait(10)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()  # TO GET LOGIN
        time.sleep(2)
        self.logger.info("****************SUCCESSFULLY LOGIN INTO LEGALPLEX WEBPORTAL*******************")
        self.memo = Mycases_AddMemos(self.driver)
        self.driver.implicitly_wait(10)
        self.memo.clkonhomemycase()
        self.memo.entnamonsearch(name)
        self.memo.seledataset(dataset)
        self.memo.clkonsearchbtn()
        self.memo.clkonseacredname(clientname)
        time.sleep(2)
        self.memo.clkonMemosFiles()
        time.sleep(2)
        self.memo.clkonnewMemo()
        time.sleep(2)
        self.memo.selAcessLevel(level)
        self.memo.entTextOnMemo(MemoText)
        time.sleep(2)
        self.memo.clkonsave()
        # self.memo.clkonclear()
        # time.sleep(2)
        # self.memo.clkonclose()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        #print(self.message)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="save New Memo successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Sucessfully added New Memo *****")
                self.logger.info("***** Tc026_3_1_Testcase is passed *******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="unable to added the new memo",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("*********** unable to added the new memo *******************")
                self.logger.info("*********** Tc026_3_1_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()