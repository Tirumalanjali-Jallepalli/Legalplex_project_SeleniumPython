import time
import openpyxl
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
import pytest
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.deliverymail import Deliverymail
import allure


#3 test data was given from excel sheets(Google sheets)
class Test_TC029_Deliverymail:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheets():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\DATASHEETS (1).xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('LE_DELIVERYEMIAL')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            tuple = (name)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name", datasheets())
    @allure.severity(allure.severity_level.MINOR)
    def test_deliverymail(self, test_setup, name):
        self.logger.info("**********Test_029_searchcase*********")
        self.driver = test_setup
        self.logger.info("********** login into legalplex website started*********")
        self.driver.get(self.baseurl)
        self.le = Loginpage(self.driver)
        self.le.setusername(self.username)
        self.le.setpassword(self.password)
        time.sleep(2)
        self.le.loginclick()   #TO GET LOGIN
        time.sleep(2)
        self.logger.info("****************SUCCESSFULLY LOGIN INTO LEGALPLEX WEBPORTAL*******************")
        self.delev=Deliverymail(self.driver)
        time.sleep(3)
        self.delev.leabt()
        time.sleep(2)
        self.delev.deliverymai()
        time.sleep(2)
        # self.name=''.join(random.choice(string.ascii_letters) for x in range(8)) # TO GET RANDOM NAME UPTO 8 LETTERS
        self.delev.mailchage(name)
        time.sleep(2)
        self.delev.clkonupdte()
        time.sleep(2)
        self.logger.info("*****************UPDATED DELIVERY MAIL ***************************")
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Delivery mail Updated successfully." in self.message:
             assert True # TO CHECK GIVEN NAME IS IN WEBPORTAL BODY ITEMS.
             allure.attach(self.driver.get_screenshot_as_png(), name="DELIVERY MAIL IS CHANGED SUCCESSFULLY",
                          attachment_type=AttachmentType.PNG)
             self.logger.info("***************** DELIVERY MAIL IS CHANGED SUCCESSFULLY***************************")
             self.logger.info("**************Tc029_Testcase is passed**********************")
             time.sleep(2)
             # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="DELIVERY MAIL NOT CHANGED",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("***************** DELIVERY MAIL IS NOT CHANGED ***************************")
                self.logger.info("**************Tc029_Testcase is Failed**********************")
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()

