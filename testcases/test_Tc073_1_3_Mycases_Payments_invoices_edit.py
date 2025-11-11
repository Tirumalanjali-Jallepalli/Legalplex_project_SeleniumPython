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


class Test_TC073_1_3_Mycases_Invoices_edit:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets.xlsx"  #7datasheet
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('add_invoice_edit')
        rows = sheet.max_row
        for r in range(2, rows + 1):
            name = sheet.cell(r, 1).value
            dataset = sheet.cell(r, 2).value
            clientname = sheet.cell(r, 3).value
            newclient = sheet.cell(r, 4).value
            fname = sheet.cell(r, 5).value
            lname = sheet.cell(r, 6).value
            mail = sheet.cell(r, 7).value
            add1 = sheet.cell(r, 8).value
            add2 = sheet.cell(r, 9).value
            city = sheet.cell(r, 10).value
            state = sheet.cell(r, 11).value
            zip = int(sheet.cell(r, 12).value)
            discount = sheet.cell(r, 13).value
            edittask = sheet.cell(r, 14).value
            editdescript = sheet.cell(r, 15).value
            editunitcost = sheet.cell(r, 16).value
            hours = sheet.cell(r, 17).value
            terms = sheet.cell(r, 18).value

            tuple = (name, dataset, clientname, newclient, fname, lname, mail, add1, add2, city, state, zip, discount,
                     edittask, editdescript, editunitcost, hours, terms)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dataset, clientname, newclient, fname, lname, mail, add1, add2, city, state, zip,"
                             " discount, edittask, editdescript, editunitcost, hours, terms", datasheet())

    @allure.severity(allure.severity_level.MINOR)
    def test_invoice_edit(self, test_setup, name, dataset, clientname, newclient, fname, lname, mail, add1, add2,
                             city, state, zip, discount, edittask, editdescript, editunitcost, hours, terms):
        self.logger.info("**********Test_073_1_3_addInvoice edit*********")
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
        self.invoice.clkoneditbtn()
        time.sleep(2)
        self.invoice.clkoneditclient()
        self.invoice.entfname(fname)
        time.sleep(2)
        self.invoice.entlname(lname)
        self.invoice.entmail(mail)
        time.sleep(2)
        self.invoice.entadd1(add1)
        self.invoice.entadd2(add2)
        time.sleep(2)
        self.invoice.entcity(city)
        self.invoice.entstate(state)
        time.sleep(2)
        self.invoice.entzip(zip)
        time.sleep(2)
        self.invoice.clkonnewclient_save()
        time.sleep(2)
        self.invoice.entdiscount(discount)
        time.sleep(2)
        self.invoice.entdate('April, 2022', 'Friday, April 08, 2022')
        self.invoice.enttask(edittask)
        time.sleep(2)
        self.invoice.enttimeentrynotes(editdescript)
        time.sleep(2)
        self.invoice.entrate(editunitcost)
        time.sleep(2)
        self.invoice.enthours(hours)
        time.sleep(2)
        self.invoice.entterms(terms)
        time.sleep(2)
        self.invoice.btnsave()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Invoice updated successfully" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Invoice updated successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Successfully update invoice *****")
                self.logger.info("***** Tc073_1_3_Testcase is passed *******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Failed while Updating your invoice.",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("*********** Failed while updating your invoice *******************")
                self.logger.info("*********** Tc073_1_3_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()


