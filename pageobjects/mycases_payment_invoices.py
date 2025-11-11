import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class Mycases_PaymentInvoices:

    btn_homemycase_xpath="//div[@class='middleNav']//a//span[text()='My Cases']" #home button
    txt_searchname_id="contentMainbody_usSearchControl1_txtSearchText"  #search box
    drp_selelements_xpath = "//table[@class='mainForm simpletable']//ul//li//a[@href='#']"
    btn_search_id="contentMainbody_usSearchControl1_btnSubmit"
    all_elements_xpath="//table[@class='wrapText']//tbody//td//a"  #all elements related to your search

            #-----payments related paths------

    btn_paymentsbtn_xpath = '//*[@id="caseDetailsMenu"]/li[5]/a/span'
    btn_newbtn_xpath = '//*[@id="lnkAddInvoice"]/span'

    clkclent_id='contentBody_ddlInvoicePerson'
    clkoneditclient_xpath='//*[@id="0"]/td/a'
    clkonbillingdate_id='contentBody_txtinvoiceBillingDate'
    selectdate = "//tbody[@id='contentBody_ajcalInvoiceBillingDate_daysBody']//td//div"
    txtondiscount_id='contentBody_txtinvoiceDiscountPercent'

    txt_firstname_id='contentBody_txtinvoicepersonFirstName'
    txt_lastname_id='contentBody_txtinvoicepersonLastName'
    txt_email_id='contentBody_txtinvoicepersonEmailAddress'
    txt_address1_id='contentBody_txtinvoicepersonAddressLine1'
    txt_address2_id='contentBody_txtinvoicepersonAddressLine2'
    txt_city_id='contentBody_txtinvoicepersonCity'
    txt_state_id='contentBody_txtinvoicepersonState'
    txt_zip_id='contentBody_txtinvoicepersonZIP'
    clk_newclientsave_xpath='//*[@id="contentBody_btnInvoiceAddressAdd"]'
    clk_newclientclear_xpath='//*[@id="contentBody_btnInvoiceAddressClear"]'
    clk_newclientclose_xpath='//*[@id="contentBody_btnInvoiceAddressClose"]'
            #-----task & item related paths----
    txtontask_id = '//input[@name="invoiceItemName"]'
    txtnotes_xpath = '//textarea[@name="invoiceItemDescription"]'
    txtrate_xpath='//td[@class="column3"]//input'
    txthours_xpath='//td[@class="column4"]//input'
    dropdown_tax1='//*[@id="invoiceTime"]/tbody/tr[1]/td[5]/select'
    dropdown_tax2='//*[@id="invoiceTime"]/tbody/tr[1]/td[6]/select'
    clcondelete_xpath = '//td[@class="column7"]/a'

    clkonaddline_id = 'contentBody_ddlAddLine'
    txtterms_id = 'contentBody_txtinvoiceTermsAndConditions'
    txtinvoiceinternalnotes_id = 'contentBody_txtinvoiceNotes'
    txtvisibletoclient_id = 'contentBody_txtinvoiceNotesVisibleToClient'

    clkonsaveandsendemail_id = 'contentBody_btnInvoiceAddandSendMail'
    clkonsave_id = 'contentBody_btnInvoiceAdd'
    clkoncancel = 'contentBody_btnInvoiceCancel'

    ########## Invices SEND #############
    clksend_xpath = "//div[@id='invoicebody']//div//tbody//a[@class='sendpdf seperator']"
    txtsendemail_id = 'txtinvoicepersonEmailAddress'
    clkonsendmail_yes_id = 'btnSendMailYes'
    clkonsendmail_no_id = 'btnSendMailNo'




    def __init__(self, driver):
        self.driver = driver

    def clkonhomemycase(self):
        self.driver.find_element(By.XPATH, self.btn_homemycase_xpath).click()

    def entnamonsearch(self, name):
        self.driver.find_element(By.ID, self.txt_searchname_id).send_keys(name)

    def seledataset(self, datasetname):
        self.driver.find_element(By.XPATH,
                                 '//*[@id="contentMainbody_usSearchControl1_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/div/a').click()
        time.sleep(2)
        elements = self.driver.find_elements(By.XPATH, self.drp_selelements_xpath)
        time.sleep(2)
        # print(elements)
        for ele in elements:
            if ele.text == datasetname:
                ele.click()
                break

    def clkonsearchbtn(self):
        self.driver.find_element(By.ID, self.btn_search_id).click()

    def clkonseacredname(self, name):
        all_names = self.driver.find_elements(By.XPATH, self.all_elements_xpath)
        for names in all_names:
            if names.text == name + " ":
                names.click()
                break

    def clkonpaymentssbtn(self):
        window_after = self.driver.window_handles[1] #for this code we have create Function and call whenever it's required.
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.btn_paymentsbtn_xpath).click()

    def clkonnewbtn(self):
        self.driver.find_element(By.XPATH, self.btn_newbtn_xpath).click()

    def clkonclient(self, value):
        select = Select(self.driver.find_element(By.ID, self.clkclent_id))
        select.select_by_visible_text(value)

    def clkoneditclient(self):
        self.driver.find_element(By.XPATH, self.clkoneditclient_xpath).click()

    def entfname(self, fname):
        self.driver.find_element(By.ID, self.txt_firstname_id).clear()
        self.driver.find_element(By.ID, self.txt_firstname_id).send_keys(fname)

    def entlname(self, lname):
        self.driver.find_element(By.ID, self.txt_lastname_id).clear()
        self.driver.find_element(By.ID, self.txt_lastname_id).send_keys(lname)

    def entmail(self, mail):
        self.driver.find_element(By.ID, self.txt_email_id).clear()
        self.driver.find_element(By.ID, self.txt_email_id).send_keys(mail)

    def entadd1(self, add1):
        self.driver.find_element(By.ID, self.txt_address1_id).clear()
        self.driver.find_element(By.ID, self.txt_address1_id).send_keys(add1)
    def entadd2(self, add2):
        self.driver.find_element(By.ID, self.txt_address2_id).clear()
        self.driver.find_element(By.ID, self.txt_address2_id).send_keys(add2)

    def entcity(self, city):
        self.driver.find_element(By.ID, self.txt_city_id).clear()
        self.driver.find_element(By.ID, self.txt_city_id).send_keys(city)

    def entstate(self, state):
        self.driver.find_element(By.ID, self.txt_state_id).clear()
        self.driver.find_element(By.ID, self.txt_state_id).send_keys(state)

    def entzip(self, zip):
        self.driver.find_element(By.ID, self.txt_zip_id).clear()
        self.driver.find_element(By.ID, self.txt_zip_id).send_keys(zip)

    def clkonnewclient_save(self):
        self.driver.find_element(By.XPATH, self.clk_newclientsave_xpath).click()

    def clkonnewclient_clear(self):
        self.driver.find_element(By.XPATH, self.clk_newclientclear_xpath).click()

    def clkonnewclient_close(self):
        self.driver.find_element(By.XPATH, self.clk_newclientclose_xpath).click()

    def entdiscount(self, discount):
        self.driver.find_element(By.ID, self.txtondiscount_id).send_keys(discount)

    def entdate(self, month, date):
        self.driver.find_element(By.ID, self.clkonbillingdate_id).click()
        self.selectmonth='//*[@id="contentBody_ajcalInvoiceBillingDate_title"]'
        while True:
            element = self.driver.find_element(By.XPATH, self.selectmonth)
            if element.text == month:
                element.click()
                break
            else:
                self.driver.find_element(By.XPATH, '//*[@id="contentBody_ajcalInvoiceBillingDate_nextArrow"]').click()


        monthyear = self.driver.find_elements(By.XPATH, self.selectdate)
        for ele in monthyear:
            if ele.get_attribute("title") == date:
                ele.click()
                break

    def enttask(self, task):
        self.driver.find_element(By.XPATH, self.txtontask_id).clear()
        self.driver.find_element(By.XPATH, self.txtontask_id).send_keys(task)

    def enttimeentrynotes(self, notes):
        self.driver.find_element(By.XPATH, self.txtnotes_xpath).clear()
        self.driver.find_element(By.XPATH, self.txtnotes_xpath).send_keys(notes)

    def entrate(self, rate):
        self.driver.find_element(By.XPATH, self.txtrate_xpath).clear()
        self.driver.find_element(By.XPATH, self.txtrate_xpath).send_keys(rate)

    def enthours(self, hours):
        self.driver.find_element(By.XPATH, self.txthours_xpath).clear()
        self.driver.find_element(By.XPATH, self.txthours_xpath).send_keys(hours)

    def enttax1(self, tax1):
        select = Select(self.driver.find_element(By.XPATH, self.dropdown_tax1))
        select.select_by_visible_text(tax1)

    def enttax2(self, tax2):
        select = Select(self.driver.find_element(By.XPATH, self.dropdown_tax2))
        select.select_by_visible_text(tax2)

    def btnaction(self):
        self.driver.find_element(By.ID, self.clcondelete_xpath).click()

    #Iten related methods
    # def entItem(self, item):
    #     self.driver.find_element(By.XPATH, self.txtonitem_xpath).send_keys(item)
    # def entdescription(self, descript):
    #     self.driver.find_element(By.XPATH, self.txtonitem_xpath).send_keys(descript)

    def btnaddline(self, value):
        select = Select(self.driver.find_element(By.ID, self.clkonaddline_id))
        select.select_by_visible_text(value)

    def entterms(self, terms):
        self.driver.find_element(By.ID, self.txtterms_id).send_keys(terms)

    def entInternalNotes(self, internalnotes):
        self.driver.find_element(By.ID, self.txtinvoiceinternalnotes_id).send_keys(internalnotes)

    def entnotesvisibletoclient(self, visiblenotes):
        self.driver.find_element(By.ID, self.txtvisibletoclient_id).send_keys(visiblenotes)

    def btnsaveandsendemail(self):
        self.driver.find_element(By.ID, self.clkonsaveandsendemail_id).click()

    def btnsave(self):
        self.driver.find_element(By.ID, self.clkonsave_id).click()

    def btncancel(self):
        self.driver.find_element(By.ID, self.clkoncancel).click()

                ########## Invices PDF #############
    clkpdf_xpath="//div[@id='invoicebody']//div//tbody//a[@class='viewpdf seperator']"
    clkdownload_xpath='//*[@id="icon"]/iron-icon'

    def clkonpdfbtn(self):
        self.driver.find_element(By.XPATH, self.clkpdf_xpath).click()

    def clkdownload(self):
        window_after = self.driver.window_handles[1]  # for this code we have create Function and call whenever it's required.
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clkdownload_xpath).click()

    ########## Invices SEND #############
    def btnsend(self):
        self.driver.find_element(By.XPATH, self.clksend_xpath).click()

        # all_names = self.driver.find_elements(By.XPATH, self.all_elements_xpath)
        # for names in all_names:
        #     if names.text == name:
        #         names.click()
        #         break

    def entsendmail(self, sendmail):
        self.driver.find_element(By.ID, self.txtsendemail_id).clear()
        self.driver.find_element(By.ID, self.txtsendemail_id).send_keys(sendmail)

    def btnsendmailyes(self):
        self.driver.find_element(By.ID, self.clkonsendmail_yes_id).click()
    def btnsendmailno(self):
        self.driver.find_element(By.ID, self.clkonsendmail_no_id).click()

     ########## Enter Payment #############
    clkenterpayment_xpath = "//a[@class='addpayment seperator']"
    txtenteramount_id='txtpaymentAmount'
    selpayfull_xpath='//*[@id="payinfull"]'
    selapplycredit_xpath='//*[@id="applycredit"]'
    seltype_xpath='//*[@id="pnlPaymentAdd"]/div/div[2]/div[1]/div[2]/div[1]/div/select'

    txtpaymentdate_id='txtpaymentDate'
    txtpaynote_id='txtpaymentNote'
    txtpaynotesvisibletoclient_id='txtpaymentNotesVisibleToClient'
    clkpaysave_xpath='//*[@id="btnPaymentAdd"]'
    clkpayclear_xpath='//*[@id="btnPaymentAddClear"]'
    clkpayclose_xpath='//*[@id="btnPaymentAddCancel"]'



    ########## Enter Payment #############
    def btnenterpayment(self):
        self.driver.find_element(By.XPATH, self.clkenterpayment_xpath).click()

    def entpaymentamount(self, payamount):
        self.driver.find_element(By.ID, self.txtenteramount_id).send_keys(payamount)

    def selpayful(self):
        self.driver.find_element(By.XPATH, self.selpayfull_xpath).click()

    def selapplycredit(self):
        self.driver.find_element(By.XPATH, self.selapplycredit_xpath).click()

    def seltype(self, type):
        select = Select(self.driver.find_element(By.XPATH, self.seltype_xpath))
        select.select_by_value(type)

    def entpaymentdate(self, paydate):
        self.driver.find_element(By.ID, self.txtpaymentdate_id).clear()
        self.driver.find_element(By.ID, self.txtpaymentdate_id).send_keys(paydate)

    def entpaynote(self, paynote):
        self.driver.find_element(By.ID, self.txtpaynote_id).send_keys(paynote)

    def entpaynotesvisible(self, paynotevisible):
        self.driver.find_element(By.ID, self.txtpaynotesvisibletoclient_id).send_keys(paynotevisible)

    def btnpaysave(self):
        self.driver.find_element(By.XPATH, self.clkpaysave_xpath).click()

    def btnpayclear(self):
        self.driver.find_element(By.XPATH, self.clkpayclear_xpath).click()

    def btnpayclose(self):
        self.driver.find_element(By.XPATH, self.clkpayclose_xpath).click()

        ########## Delete action #############

    clkdeleteaction_xpath = "//a[@class='deleteitem deleteinvoice']"
    clkonradiobtn_xpath="//table[@id='rblInvoiceDelete']//td//input"
    '//*[@id="rblInvoiceDelete"]/tbody/tr[1]/td/label'
    clkondelyes_id='btnInvoiceDeleteYes'
    clkonconfirmdelyes_id='btnDeleteYes'
    clkonconfirmdelno_id='btnDeleteNo'
    clkondelno_id='btnInvoiceDeleteNo'

        ########## Delete action #############
    def btndelete(self):
        self.driver.find_element(By.XPATH, self.clkdeleteaction_xpath).click()

    def clkonradiobtn(self, value):
        if value == '0':
            self.driver.find_element(By.ID, self.clkonradiobtn_xpath).click()
        elif value == '1':
            self.driver.find_element(By.ID, self.clkonradiobtn_xpath).click()
        else:
            print('value is not found')

    def btndelyes(self):
        self.driver.find_element(By.ID, self.clkondelyes_id).click()

    def btndelconfirmyes(self):
        self.driver.find_element(By.ID, self.clkonconfirmdelyes_id).click()

    def btndelconfirmno(self):
        self.driver.find_element(By.ID, self.clkonconfirmdelno_id).click()

    def btndelno(self):
        self.driver.find_element(By.ID, self.clkondelno_id).click()

    ########## Edit Payments #############
    clkedit_xpath="//a[@class='seperator editinvoice']"
    clkonedittask_xpath='//*[@id="invoiceTime"]/tbody/tr[1]/td[1]/a'
    selnewtaskdrop_xpath='//td[@class="column1"]//ul//li'

    clkonedit_item_xpath = '//*[@id="invoiceItems"]/tbody/tr[1]/td[1]/a'
    selnewitemdrop_xpath = '//td[@class="column1"]//ul//li'


    txtnameedit_id='contentBody_txtItemName'
    txtunitcostedit_id='contentBody_txtItemUnitCost'
    txtquantityedit_id='contentBody_txtItemQuantity'
    edittax1_xpath='//*[@id="invoiceItemTaxes"]/td[1]/select'
    edittax2_xpath='//*[@id="invoiceItemTaxes"]/td[2]/select'
    txteditdescription_id='contentBody_txtItemDescription'
    clkeditnewtasksave_xpath='//*[@id="contentBody_btnInvoiceItemAdd"]'
    clkeditnewtaskclear_xpath='//*[@id="contentBody_btnInvoiceItemClear"]'
    clkeditnewtaskclose_xpath='//*[@id="contentBody_btnInvoiceItemClose"]'

    def clkoneditbtn(self):
        self.driver.find_element(By.XPATH, self.clkedit_xpath).click()

    def btnnewtask(self, task):
        self.driver.find_element(By.XPATH, self.clkonedittask_xpath).click()
        time.sleep(2)
        elements = self.driver.find_elements(By.XPATH, self.selnewtaskdrop_xpath)
        time.sleep(2)
        # print(elements)
        for ele in elements:
            if ele.text == task:
                ele.click()
                break

    def entnewItem(self, Item):
        self.driver.find_element(By.XPATH, self.clkonedit_item_xpath).click()
        time.sleep(2)
        elements = self.driver.find_elements(By.XPATH, self.selnewitemdrop_xpath)
        time.sleep(2)
        # print(elements)
        for ele in elements:
            if ele.text == Item:
                ele.click()
                break

    def editname(self, editname):
        self.driver.find_element(By.ID, self.txtnameedit_id).send_keys(editname)

    def editunitcost(self, unicostedit):
        self.driver.find_element(By.ID, self.txtunitcostedit_id).send_keys(unicostedit)

    def editquant(self, editquantity):
        self.driver.find_element(By.ID, self.txtquantityedit_id).send_keys(editquantity)

    def entedittax1(self, edittax1):
        select = Select(self.driver.find_element(By.XPATH, self.edittax1_xpath))
        select.select_by_visible_text(edittax1)

    def entedittax2(self, edittax2):
        select = Select(self.driver.find_element(By.XPATH, self.edittax2_xpath))
        select.select_by_visible_text(edittax2)

    def editdescrip(self, editdescription):
        self.driver.find_element(By.ID, self.txteditdescription_id).send_keys(editdescription)

    def editnewtasksave(self):
        self.driver.find_element(By.XPATH, self.clkeditnewtasksave_xpath).click()

    def editnewtaskclear(self):
        self.driver.find_element(By.XPATH, self.clkeditnewtaskclear_xpath).click()

    def editnewtaskclose(self):
        self.driver.find_element(By.XPATH, self.clkeditnewtaskclose_xpath).click()


        ####### todays payments collected ######
    clkontodaybtn_xpath = '//*[@id="header"]/div[2]/ul/li[1]/a/span'
    invoicenumber_xpath = '//div[@id="invoicebody"]//table//td//b'

    def searchinvoice(self, name):
        enterpay=self.driver.find_element(By.XPATH, self.clkenterpayment_xpath)
        all_names = self.driver.find_elements(By.XPATH, self.invoicenumber_xpath)
        for names in all_names:
            if names.text == name:
                print(name)
                enterpay.click()
                break

    # def btnenterpayment(self):
    #     self.driver.find_element(By.XPATH, self.clkenterpayment_xpath).click()
    def clkontodaysbtn(self):
        window_after = self.driver.window_handles[0] #for this code we have create Function and call whenever it's required.
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clkontodaybtn_xpath).click()







