import time
import allure
import openpyxl
import pytest
from allure_commons.types import AttachmentType
from selenium.webdriver.common.by import By
from pageobjects.loginpage import Loginpage
from utilities.readproperties import Readdata
from utilities.customLogger import LogGen
from pageobjects.settings_manageInvoiceItems_taxes import ManageInvoicesTaxes


class Test_Tc061_settings_ManageInvoiceItemsTaxes:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = r"C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets.xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('settings_manageInvoices')
        rows = sheet.max_row
        for r in range(2, rows+1):
            name = sheet.cell(r, 1).value
            serviceType = sheet.cell(r, 2).value
            unitCost = sheet.cell(r, 3).value
            Quantity = sheet.cell(r, 4).value
            Tax1 = sheet.cell(r, 5).value
            Tax2 = sheet.cell(r, 6).value
            Description = sheet.cell(r, 7).value
            select_drp = sheet.cell(r, 8).value

            tuple = (name, serviceType, unitCost ,Quantity, Tax1, Tax2, Description, select_drp)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, serviceType, unitCost ,Quantity, Tax1, Tax2, Description, select_drp", datasheet())
    @allure.severity(allure.severity_level.NORMAL)
    def test_manageInvoiceItemsTaxes(self, test_setup, name, serviceType, unitCost ,Quantity, Tax1, Tax2, Description, select_drp):
        self.logger.info("**********Test_061_Manage Invoices & Taxes*********")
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
        self.invoice = ManageInvoicesTaxes(self.driver)
        self.invoice.clkonSettings()
        time.sleep(2)
        self.invoice.clkonManageInvoices_Taxes()
        time.sleep(2)
        self.invoice.clkonNew()
        time.sleep(2)
        self.invoice.entName(name)
        self.invoice.sel_ServiceType(serviceType)
        self.invoice.entUnitCost(unitCost)
        self.invoice.entQuantity(Quantity)
        self.invoice.selTax1(Tax1)
        self.invoice.selTax2(Tax2)
        self.invoice.entDescription(Description)
        time.sleep(2)
        self.invoice.clkonClear()
        time.sleep(2)
        self.invoice.clkonClose()
        time.sleep(2)
        self.invoice.seldropdown(select_drp)
        # self.invoice.clkonSave()
        # self.invoice.seldropdown('All')
        #
        self.invoice.clkOndel()
        time.sleep(2)
        self.invoice.clkDelYes()
        time.sleep(2)
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Item added successfully." in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Item added successfully.",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Item added successfully. *****")
                self.logger.info("***** Tc061_Testcase is passed *******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Unable to add the Item",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("*********** Unable to add the Item *******************")
                self.logger.info("*********** Tc061_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.le.logoutclick()
            self.driver.quit()

