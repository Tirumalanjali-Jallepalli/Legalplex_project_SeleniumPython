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


class Test_TC073_Mycases_addInvoices:
    baseurl = Readdata.applicationurl()
    username = Readdata.username()
    password = Readdata.password()
    logger = LogGen.log()

    @staticmethod
    def datasheet():
        list = []
        path = "C:\\Users\\jaya.degala.DIT\\Downloads\\datasheets.xlsx"
        workbook = openpyxl.load_workbook(path)
        sheet = workbook.get_sheet_by_name('add_invoice')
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
            newtask = sheet.cell(r, 14).value
            editname = sheet.cell(r, 15).value
            editunitcost = sheet.cell(r, 16).value
            editquant = sheet.cell(r, 17).value
            edittax1 = sheet.cell(r, 18).value
            edittax2 = sheet.cell(r, 19).value
            editdescript = sheet.cell(r, 20).value
            newitem = sheet.cell(r, 21).value
            editname1 = sheet.cell(r, 22).value
            editunitcost1 = sheet.cell(r, 23).value
            editquant1 = sheet.cell(r, 24).value
            edittax01 = sheet.cell(r, 25).value
            edittax02 = sheet.cell(r, 26).value
            editdescript1 = sheet.cell(r, 27).value
            terms = sheet.cell(r, 28).value
            internalnotes = sheet.cell(r, 29).value
            notesvisibletoclient = sheet.cell(r, 30).value

            tuple = (name, dataset, clientname, newclient, fname, lname, mail, add1, add2, city, state, zip, discount, newtask, editname,	editunitcost, editquant,
                        edittax1, edittax2, editdescript, newitem,	editname1, editunitcost1, editquant1,
                     edittax01, edittax02, editdescript1, terms, internalnotes, notesvisibletoclient)
            list.append(tuple)
        return list

    @pytest.mark.parametrize("name, dataset, clientname, newclient, fname, lname, mail, add1, add2, city, state, zip, "
                             "discount, newtask, editname, editunitcost, editquant, edittax1, edittax2, editdescript, "
                             "newitem, editname1, editunitcost1, editquant1, edittax01, edittax02, editdescript1, "
                             "terms, internalnotes, notesvisibletoclient", datasheet())
    @allure.severity(allure.severity_level.MINOR)
    def test_addinvoice(self, test_setup, name, dataset, clientname, newclient, fname, lname, newtask, mail, add1,
                        add2, city, state, zip, discount, editname, editunitcost, editquant, edittax1, edittax2,
                        editdescript, newitem, editname1, editunitcost1, editquant1, edittax01, edittax02,
                        editdescript1, terms, internalnotes, notesvisibletoclient):
        self.logger.info("**********Test_073_addInvoice saveandsendmail*********")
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
        self.invoice.clkonnewbtn()
        time.sleep(2)
        self.invoice.clkonclient(newclient)
        self.invoice.entfname(fname)
        self.invoice.entlname(lname)
        self.invoice.entmail(mail)
        self.invoice.entadd1(add1)
        self.invoice.entadd2(add2)
        self.invoice.entcity(city)
        self.invoice.entstate(state)
        self.invoice.entzip(zip)
        self.invoice.clkonnewclient_save()
        time.sleep(2)
        self.invoice.entdiscount(discount)
        self.invoice.entdate('April, 2022', 'Friday, April 08, 2022')
        # self.invoice.enttask('meeting2')
        # self.invoice.enttimeentrynotes('test')
        # self.invoice.entrate('250')
        # self.invoice.enthours('2')
        # self.invoice.enttax1('GST')
        # self.invoice.enttax2('IST')
        self.invoice.btnnewtask(newtask)
        time.sleep(2)
        self.invoice.editname(editname)
        self.invoice.editunitcost(editunitcost)
        self.invoice.editquant(editquant)
        self.invoice.entedittax1(edittax1)
        self.invoice.entedittax2(edittax2)
        self.invoice.editdescrip(editdescript)
        time.sleep(2)
        self.invoice.editnewtasksave()
        time.sleep(2)
        self.invoice.entnewItem(newitem)
        time.sleep(2)
        self.invoice.editname(editname1)
        self.invoice.editunitcost(editunitcost1)
        self.invoice.editquant(editquant1)
        self.invoice.entedittax1(edittax01)
        self.invoice.entedittax2(edittax02)
        self.invoice.editdescrip(editdescript1)
        time.sleep(2)
        self.invoice.editnewtasksave()
        time.sleep(2)
        self.invoice.entterms(terms)
        time.sleep(2)
        self.invoice.entInternalNotes(internalnotes)
        time.sleep(2)
        self.invoice.entnotesvisibletoclient(notesvisibletoclient)
        time.sleep(2)
        self.invoice.btnsaveandsendemail()
        time.sleep(5)
        # self.driver.quit()
        self.message = self.driver.find_element(By.TAG_NAME, "body").text
        try:
            if "Compose Fax" in self.message:
                assert True
                allure.attach(self.driver.get_screenshot_as_png(), name="Invoice payments save and send mail successfully",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("**** Invoice payments save and send mail successfully *****")
                self.logger.info("***** Tc073_Testcase is passed *******")
                time.sleep(2)
                # self.le.logoutclick()
            else:
                allure.attach(self.driver.get_screenshot_as_png(), name="Failed while Invoice payments save and send mail",
                              attachment_type=AttachmentType.PNG)
                self.logger.info("*********** Failed while Invoice payments save and send mail *******************")
                self.logger.info("*********** Tc073_Testcase is Failed ***************************")
                time.sleep(2)
                assert False
        except Exception as e:
            print(e)
        finally:
            self.driver.quit()