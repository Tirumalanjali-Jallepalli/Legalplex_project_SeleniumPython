import random
import string
import time

from selenium.webdriver.common.by import By



class MycontactNewperson:
    btn_homemycontacts_xpath="//a[@href='mycontacts']//span"
   #btn_newbutto_xpath='//*[@id="contentMainbody_lnkAddMyContact"]/span'
    btn_newbutto_xpath = '//*[@id="contentMainbody_lnkAddMyContact"]'
    #//span[@id='contentMainbody_lnkAddMyContact']//span
    btn_addperson_id="personlnk"
    txt_newper_fname_id="contentMainbody_txtpersonFirstName"
    txt_newper_lname_id="contentMainbody_txtpersonLastName"
    txt_newper_email_id="contentMainbody_txtEmailAddress"
    #drp_sele_mouth_xpath="//table[@class='cd_table']//tbody//select[@id='contentMainbody_ddlCPMonth']//option" #to get all mounths( xpath is Not working)
    #drp_sele_day_xpath="//table[@class='cd_table']//tbody//select[@id='contentMainbody_ddlCPDay']//option" # to get all days in dropdown.( xpath is Not working)
    #drp_sele_year_xpath="//table[@class='cd_table']//tbody//select[@id='contentMainbody_ddlCPYear']//option"  #to get all years in dropdown.( xpath is Not working)
    drp_sele_Dob_xpath="//table[@class='cd_table']//tbody//ul//li//a[@href='#']" #to get overall dateofbirths
    drp_sele_dob_day_xpath= '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[2]/div/a'
    drp_sele_dob_year_xpath = '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[3]/div/a'
    rabtn_xpath="//table[@id='contentMainbody_rblSex']//td//input"
    txt_faxnum_id="contentMainbody_txtpersonFaxPhone"
    txt_licensce_id="contentMainbody_txtpersonLicenseNumber"
    #drp_licienscestate_xpath="//table[@class='cd_table']//tbody//select[@id='contentMainbody_ddlLicenseState']//option"
    txt_mobileph_id="contentMainbody_txtpersonMobilePhone"
    txt_homeph_id="contentMainbody_txtpersonHomePhone"
    txt_workph1_id="contentMainbody_txtpersonWorkPhone1"
    txt_workph2_id="contentMainbody_txtpersonWorkPhone2"
    btn_newpercontactsave_id="contentMainbody_btnSave"
    btn_newper_clear_id="contentMainbody_btnClear"
    btn_newper_cancel_id="contentMainbody_btnCancel"

    def __init__(self, driver):
        self.driver = driver

    def clkonhomemycontact(self):
        self.driver.find_element(By.XPATH, self.btn_homemycontacts_xpath).click()

    def clkonnewbutto(self):
        self.driver.find_element(By.XPATH, self.btn_newbutto_xpath).click()

    def clkonaddperson(self):
        self.driver.find_element(By.ID , self.btn_addperson_id).click()

    def entfname(self, fname):
        self.driver.find_element(By.ID, self.txt_newper_fname_id).send_keys(fname)

    def entlname(self, lname):
        self.driver.find_element(By.ID, self.txt_newper_lname_id).send_keys(lname)

    def entemail(self, email):
        #email=''.join(random.choice(string.ascii_letters) for x in range(8))+"@gmail.com"
        self.driver.find_element(By.ID, self.txt_newper_email_id ).send_keys(email)

    def clkonmounth(self, mounthvalue):
        self.driver.find_element(By.XPATH,
                            '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[1]/div/a').click() #click on mounth dropdown
        time.sleep(2)
        all_mounths=self.driver.find_elements(By.XPATH, self.drp_sele_Dob_xpath)
        for mounth in all_mounths:
            if mounth.text==mounthvalue:
                mounth.click()
                break


    def clkonday(self,dayvalue):
        self.driver.find_element(By.XPATH,
                            '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[2]/div/a').click() #click on day dropdown
        time.sleep(2)
        all_days=self.driver.find_elements(By.XPATH, self.drp_sele_Dob_xpath)
        for day in all_days:
            if day.text==dayvalue:
                day.click()
                break

    def clkonyear(self,yearvalue):
        self.driver.find_element(By.XPATH,
                            '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[3]/div/a').click() #click on year dropdown
        time.sleep(2)
        all_year=self.driver.find_elements(By.XPATH, self.drp_sele_Dob_xpath)
        for year in all_year:
            if year.text==yearvalue:
                year.click()
                break

    # def clkonday(self, dayvalue):
    #     self.driver.find_element(By.XPATH,
    #                         '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[2]/div/a').click() #click on day dropdown
    #     time.sleep(5)
    #     all_days=self.driver.find_elements(By.XPATH, self.drp_sele_dob_day_xpath)
    #     for day in all_days:
    #         if day.text==dayvalue:
    #             day.click()
    #             break
    #
    # def clkonyear(self, yearvalue):
    #     self.driver.find_element(By.XPATH,
    #                         '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[3]/div/a').click() #click on year dropdown
    #     time.sleep(5)
    #     all_year=self.driver.find_elements(By.XPATH, self.drp_sele_dob_year_xpath)
    #     for year in all_year:
    #         if year.text==yearvalue:
    #             year.click()
    #             break

    # def clkonradiobtn(self,value):
    #     all_buttons=self.driver.find_elements(By.XPATH,self.rabtn_xpath)
    #     for button in all_buttons:
    #         print(button.text)
    #         if button.text==value:
    #             button.click()
    #             break
    def clkonradiobtn(self, value):
        if value=='Male':
            self.driver.find_element(By.ID , "contentMainbody_rblSex_0").click()
        elif value=='Female':
            self.driver.find_element(By.ID, "contentMainbody_rblSex_1").click()
        else:
            print('value is not found')


    def entfaxnum(self, faxno):
        self.driver.find_element(By.ID, self.txt_faxnum_id).send_keys(faxno)


    def entliscensce(self, liscence):
        self.driver.find_element(By.ID, self.txt_licensce_id).send_keys(liscence)



    def clkonliscencestate(self, statename):
        self.driver.find_element(By.XPATH,
                                 '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[4]/td[2]/div/div/a').click()
        time.sleep(2)
        all_states=self.driver.find_elements(By.XPATH, self.drp_sele_Dob_xpath) #dob xpath is used for this liscensce state.
        time.sleep(2)
        for state in all_states:
            print(state.text)
            if state.text == statename:
                state.click()
                break



    def entmobilenum(self,phnum):
        self.driver.find_element(By.ID, self.txt_mobileph_id).send_keys(phnum)


    def enthomephone(self, homephone):
        self.driver.find_element(By.ID, self.txt_homeph_id).send_keys(homephone)

    def entworkph1(self, workphone):
        self.driver.find_element(By.ID, self.txt_workph1_id).send_keys(workphone)

    def entworkph2(self, workph2):
        self.driver.find_element(By.ID, self.txt_workph2_id).send_keys(workph2)

    def clkonsave(self):
        self.driver.find_element(By.ID, self.btn_newpercontactsave_id).click()

    def clkonclear(self):  # to clear add person detais this method is belongs to Test_TC017_1_Contacts_Addnewperson_clear.py Testcase
        self.driver.find_element(By.ID, self.btn_newper_clear_id).click()


    def clkoncancel(self):  # to clear add person detais this method is belongs to Test_TC017_1_Contacts_Addnewperson_clear.py Testcase
        self.driver.find_element(By.ID, self.btn_newper_cancel_id).click()












