from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import Select


class AddCaseLE:
    lnk_addcasebtn_xpath = "//*[@id='header']/div[2]/ul/li[2]/a/span"
    txt_firstname_id = "txtFirstName"
    txt_lastname_id = "txtLastName"
    ''' First dropdown in addcase functionality is starts here'''
    drp_maindropdown_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/div/a"
    # drp_default_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[1]/a"
    # drp_Plaintiff_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[2]/a"
    # drp_Witness_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[3]/a"
    # drp_Spouse_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[4]/a"
    # drp_Defendant_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[5]/a"
    # drp_SpoDefendant_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[6]/a"
    # drp_PublicProsecutor_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[7]/a"
    # drp_PublicDefender_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[8]/a"
    # drp_Judge_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[9]/a"
    # drp_Assistant_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[10]/a"
    # drp_PreviousAttorney_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[11]/a"
    # drp_DefenseAttorney_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[12]/a"
    # drp_Jury_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[13]/a"
    # drp_other_xpath = "//*[@id='Table2']/tbody/tr[2]/td[1]/div[2]/div/ul/li[14]/a"
    txt_phonenumber_id = "txtPhonenumber"
    txt_email_id = "txtEmailAddress"
    txt_addressname_id = "txtAddressName"
    txt_addressline1_id = "txtAddressLine1"
    txt_addressline2_id = "txtAddressLine2"
    txt_city_id = "txtCity"
    txt_txtState_id = "txtState"
    txt_zipcode_id = "txtZipCode"
    ''' secound dropdown in the addcase functionality starts here '''
    drp1_maindrpcategory_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[1]/td[2]/div[2]/div/div/a"
    drp1_Traffic_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[1]/td[2]/div[2]/div/ul/li[2]/a"
    drp1_DisorderlyCharges_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[1]/td[2]/div[2]/div/ul/li[3]/a"
    drp1_Criminal_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[1]/td[2]/div[2]/div/ul/li[4]/a"
    drp1_civil_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[1]/td[2]/div[2]/div/ul/li[5]/a"
    drp1_LandlordTenant_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[1]/td[2]/div[2]/div/ul/li[6]/a"
    drp1_RealEstate_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[1]/td[2]/div[2]/div/ul/li[7]/a"
    '''secound dropdown didn't completed'''

    '''  third dropdown stats here'''
    drp2_maindrpaccesslevel_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[2]/td[1]/div[2]/div/div/a"
    drp2_Level2andAbove_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[2]/td[1]/div[2]/div/ul/li[2]/a"
    drp2_Level3andAbove_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[2]/td[1]/div[2]/div/ul/li[3]/a"
    drp2_Level6Only_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[2]/td[1]/div[2]/div/ul/li[6]/a"

    ''' third dropdown didn't complete  '''

    ''' fourth dropdown start here'''

    drp3_maindrpstatus_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[2]/td[2]/div[2]/div/div/a"
    drp3_OpenCase_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[2]/td[2]/div[2]/div/ul/li[3]/a"
    drp3_PaymentPending_xpath = "//*[@id='cases']/div[2]/fieldset/table/tbody/tr[2]/td[2]/div[2]/div/ul/li[6]/a"

    ''' fourth dropdown didn't complete'''
    txt_casememo_id="txtdescription"
    txt_addtag_name="ctl00$contentMainbody$txtCaseTags"
    btn_clkonaddtag_id="lnkbtnAddTag"

    # this web elements belongs to Add credit testcase.
    btn_addcredit_id="btnAddCredit"
    btn_popupyes_id="btnYes"  # if you click on yes automatically case will be added.
    txt_add_amount_id="txtcreditAmount"
    drp_type_xpath='//*[@id="pnlCreditAdd"]/div/div[2]/div/div[1]/div[2]/div/div/select'
    drp_date_id="txtcreditDate"  #click on datetime picker.
    drp_selectdate_xpath="//table[@id='ajxCalendarCredit_daysTable']//tbody//td"   #total dates
    #need to add date time picker value xpath
    txt_notes_name="ctl00$contentMainbody$ucCreditAdd$txtcreditNote"
    btn_addcredit_save_id="btnCreditAdd"
    btn_addcredit_clear_id="btnCreditAddClear"
    btn_addcredit_cancel_id="btnCreditAddCancel"

    # below id belongs to addcase
    btn_addcase_clear_id="btnClearCase"
    btn_addcase_cancel_id="btnCancleCase"
    clktoday = '//*[@id="header"]/div[2]/ul/li[1]/a/span'

    btn_save_id = "btnAddcase"


    def __init__(self, driver):
        self.driver = driver

    def clkonaddcasebtn(self):
        self.driver.find_element(By.XPATH, self.lnk_addcasebtn_xpath).click()

    def set_firstname(self, firstname):
        self.driver.find_element(By.ID, self.txt_firstname_id).send_keys(firstname)

    def set_lastname(self, lastname):
        self.driver.find_element(By.ID, self.txt_lastname_id).send_keys(lastname)

        ''' first dropdown fuctions'''

    def clkondropdown(self):
        self.driver.find_element(By.XPATH, self.drp_maindropdown_xpath).click()
        time.sleep(3)
    def clkonsubdropdown(self,value):
        elements=self.driver.find_elements(By.XPATH, "//table[@id='Table2']//tbody//ul//li")
        for ele in elements:
            if ele.text == value:
                ele.click()
                break
    # def clkonsubdrop(self, input):
    #     if input == "Plaintiff":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_Plaintiff_xpath)
    #
    #     elif input == "Witness":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_Witness_xpath)
    #
    #     elif input == "Spouse (Plaintiff)":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_Spouse_xpath)
    #
    #     elif input == "Defendant":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_Defendant_xpath)
    #
    #
    #     elif input == "Spouse (Defendant)":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_SpoDefendant_xpath)
    #
    #     elif input == "Public Prosecutor":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_PublicProsecutor_xpath)
    #
    #     elif input == "Public Defender":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_PublicDefender_xpath)
    #
    #     elif input == "judge":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_Judge_xpath)
    #
    #     elif input == "Assistant":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_Assistant_xpath)
    #
    #     elif input == "Previous Attorney":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_PreviousAttorney_xpath)
    #
    #     elif input == "Defense Attorney":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_DefenseAttorney_xpath)
    #
    #     elif input == "Jury":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_Jury_xpath)
    #
    #     elif input == "Other":
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_other_xpath)
    #
    #
    #     else:
    #         self.setitem = self.driver.find_element(By.XPATH, self.drp_other_xpath)

        #self.setitem.click()

    def set_phonenumber(self, phonenumber):
        self.driver.find_element(By.ID, self.txt_phonenumber_id).send_keys(phonenumber)

    def set_email(self, email):
        self.driver.find_element(By.ID, self.txt_email_id).send_keys(email)

    def set_address1(self, address1):
        self.driver.find_element(By.ID, self.txt_addressname_id).send_keys(address1)

    def set_address2(self, address2):
        self.driver.find_element(By.ID, self.txt_addressline1_id).send_keys(address2)

    def set_address3(self, address3):
        self.driver.find_element(By.ID, self.txt_addressline2_id).send_keys(address3)

    def set_city(self, city):
        self.driver.find_element(By.ID, self.txt_city_id).send_keys(city)

    def set_state(self, state):
        self.driver.find_element(By.ID, self.txt_txtState_id).send_keys(state)

    def set_zipcode(self, zipcode):
        self.driver.find_element(By.ID, self.txt_zipcode_id).send_keys(zipcode)

        ''' secound dropdown(category)'''

    def clkondropdown1(self):
        self.driver.find_element(By.XPATH, self.drp1_maindrpcategory_xpath).click()
        time.sleep(2)

    def clkonsubdrp1(self, input):
        if input == "Traffic":
            self.setitem = self.driver.find_element(By.XPATH, self.drp1_Traffic_xpath)

        elif input == "Disorderly Charges":
            self.setitem = self.driver.find_element(By.XPATH, self.drp1_DisorderlyCharges_xpath)

        elif input == "Criminal":
            self.setitem = self.driver.find_element(By.XPATH, self.drp1_Criminal_xpath)

        elif input == "Civil":
            self.setitem = self.driver.find_element(By.XPATH, self.drp1_civil_xpath)

        elif input == "Landlord Tenant":
            self.setitem = self.driver.find_element(By.XPATH, self.drp1_LandlordTenant_xpath)


        elif input == "Real Estate":
            self.setitem = self.driver.find_element(By.XPATH, self.drp1_RealEstate_xpath)

        else:
            self.setitem = self.driver.find_element(By.XPATH, self.drp1_civil_xpath)
            time.sleep(5)

        self.setitem.click()

    def clkondropdown2(self):
        self.driver.find_element(By.XPATH, self.drp2_maindrpaccesslevel_xpath).click()
        time.sleep(2)

    def clkondrp2sub(self, input):

        if input == "Level 2 and Above":
            self.setitem = self.driver.find_element(By.XPATH, self.drp2_Level2andAbove_xpath)

        elif input == "Level 3 and Above":
            self.setitem = self.driver.find_element(By.XPATH, self.drp2_Level3andAbove_xpath)

        else:
            self.setitem = self.driver.find_element(By.XPATH, self.drp2_Level6Only_xpath)
            time.sleep(3)

        self.setitem.click()

    def clkondrp3menu(self):
        self.driver.find_element(By.XPATH, self.drp3_maindrpstatus_xpath).click()
        time.sleep(5)

    def clkondrp3sub(self, input):
        time.sleep(5)
        if input == "Open Case":
            self.setitem = self.driver.find_element(By.XPATH, self.drp3_OpenCase_xpath)

        else:
            self.setitem = self.driver.find_element(By.XPATH, self.drp3_PaymentPending_xpath)

        self.setitem.click()

    def entcasememo(self,text):
        self.driver.find_element(By.ID, self.txt_casememo_id).clear()
        self.driver.find_element(By.ID, self.txt_casememo_id).send_keys(text)


    def entaddtagname(self,text):
        self.driver.find_element(By.NAME, self.txt_addtag_name).clear()
        self.driver.find_element(By.NAME, self.txt_addtag_name).send_keys(text)

    def clkonaddtagname(self):
        self.driver.find_element(By.ID, self.btn_clkonaddtag_id).click()

    def clkonbtncredit(self):
        self.driver.find_element(By.ID, self.btn_addcredit_id).click()

    def clkonyes(self):
        self.driver.find_element(By.ID, self.btn_popupyes_id).click()

    def  entcreditamt(self, amount):
        self.driver.find_element(By.ID,self.txt_add_amount_id).send_keys(amount)

    def seletype(self):
        self.select=Select(self.driver.find_element(By.XPATH, self.drp_type_xpath))
        self.select.select_by_index("3")
    def seledate(self,value):
        self.driver.find_element(By.ID, self.drp_date_id).click()
        self.elements=self.driver.find_elements(By.XPATH, self.drp_selectdate_xpath)
        for ele in self.elements:
            if ele.text==value:
                ele.click()
                break

    def entnotes(self,text):
        self.driver.find_element(By.NAME, self.txt_notes_name).send_keys(text)

    def addcreditsave(self):
        self.driver.find_element(By.ID, self.btn_addcredit_save_id).click()

    def addcreditclear(self):
        self.driver.find_element(By.ID, self.btn_addcredit_clear_id).click()

    def addcreditcancel(self):
        self.driver.find_element(By.ID, self.btn_addcredit_cancel_id).click()

    def clkonaddcaseclear(self):
        self.driver.find_element(By.ID, self.btn_addcase_clear_id).click()

    def clkonaddcasecancel(self):
        self.driver.find_element(By.ID, self.btn_addcase_cancel_id).click()

    def addcasesave(self):
        time.sleep(5)
        self.driver.find_element(By.ID, self.btn_save_id).click()

    def clktodaybtn(self):
        self.driver.find_element(By.XPATH, self.clktoday).click()
