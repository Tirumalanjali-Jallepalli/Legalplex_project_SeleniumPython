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


class Test_TC005_todaysPaymentsCollected:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets.xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('add_invoice_enterpay')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dataset = sheet.cell(r, 2).value
            clientname = sheet.cell(r, 3).value
            payamount = sheet.cell(r, 4).value
            type = sheet.cell(r, 5).value
            #paydate = str(sheet.cell(r, 6).value)
            paynote = sheet.cell(r, 6).value
            paynotevisible = sheet.cell(r, 7).value

            tuple = (name, dataset, clientname, payamount, type, paynote, paynotevisible)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dataset, clientname, payamount, type, paynote, paynotevisible", datasheet())
    @allure.severity(allure.severity_level.MINOR)
    def test_payCollected(self, test_setup, name, dataset, clientname, payamount, type, paynote, paynotevisible):
        self.logger.info("**********Test_005_Todays payments collected*********")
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
        self.driver.implicitly_wait(10)
        self.invoice.entnamonsearch(name)
        self.invoice.seledataset(dataset)
        self.invoice.clkonsearchbtn()
        self.invoice.clkonseacredname(clientname)
        time.sleep(2)
        self.invoice.clkonpaymentssbtn()
        time.sleep(2)
        #self.invoice.searchinvoice('INV0034676')
        self.invoice.btnenterpayment()
        time.sleep(2)
        self.invoice.entpaymentamount(payamount)
        time.sleep(2)
        self.invoice.selpayful()
        #self.invoice.selapplycredit()
        self.invoice.seltype(type)
        self.invoice.entpaymentdate('3/30/2022')
        time.sleep(2)
        self.invoice.entpaynote(paynote)
        time.sleep(2)
        self.invoice.entpaynotesvisible(paynotevisible)
        time.sleep(2)
        self.invoice.btnpaysave()
        time.sleep(2)
        self.invoice.clkontodaysbtn()
        time.sleep(2)
        # self.invoice.btnpayclear()
        # time.sleep(2)
        #self.invoice.btnpayclose()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="successfully reflected in today's payments collected",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** successfully reflected in today's payments collected *****")
                self.logger.info("***** Tc005_Testcase is passed *******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Unable to reflected in today's payments collected",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("*********** Unable to reflected in today's payments collected *******************")
                self.logger.info("*********** Tc005_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()