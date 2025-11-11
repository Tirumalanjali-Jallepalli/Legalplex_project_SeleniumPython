import time
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.customLogger import LogGen
from utilities.readproperties import Readdata
from pageobjects.mycases_payment_invoices import Mycases_PaymentInvoices
import allure


class Test_TC073_1_Mycases_Invoices_PDF:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets.xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('add_invoice_send')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dataset = sheet.cell(r, 2).value
            clientname = sheet.cell(r, 3).value

            tuple = (name, dataset, clientname)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dataset, clientname", datasheet())
    @allure.severity(allure.severity_level.MINOR)
    def test_invoicespdf(self, test_setup, name, dataset, clientname):
        self.logger.info("**********Test_073_1_addInvoice PDF*********")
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
        self.invoice = Mycases_PaymentInvoices(self.driver)
        self.invoice.clkonhomemycase()
        self.driver.implicitly_wait(20)
        self.invoice.entnamonsearch(name)
        self.invoice.seledataset(dataset)
        self.invoice.clkonsearchbtn()
        self.invoice.clkonseacredname(clientname)
        time.sleep(2)
        self.invoice.clkonpaymentssbtn()
        time.sleep(2)
        self.invoice.clkonpdfbtn()
        time.sleep(10)
        # self.invoice.clkdownload()
        # time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        # print(self.message)
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Successfully open the payments Invoice PDF",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Successfully open the payments InvoicePDF *****")
                self.logger.info("***** Tc073_1_1_Testcase is passed *******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Unable to open the payments Invoice PDF",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("*********** Failed while open the payments Invoice PDF *******************")
                self.logger.info("*********** Tc073_1_1_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()