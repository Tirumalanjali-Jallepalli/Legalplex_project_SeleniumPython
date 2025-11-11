from selenium.webdriver.common.by import By

class Donotmaillists:
    btn_clkonsettings_xpath = '//*[@id="header"]/div[2]/ul/li[7]/a/span'
    btn_clicknew_xpath = '//*[@id="lnkAddDNM"]'
    txt_enterfname_id = 'contentMainbody_txtFirstName'
    txt_enterlaname_id = 'contentMainbody_txtLastName'
    txt_enteradd1_id = 'contentMainbody_txtAddress1'
    txt_enteradd2_id = 'contentMainbody_txtAddress2'
    txt_entercityname_id = 'contentMainbody_txtCity'
    txt_enterstatename_id = 'contentMainbody_txtState'
    txt_enterzipname_id = 'contentMainbody_txtZip'
    clk_save_id = 'contentMainbody_btnSave'
    clk_clear_id = 'contentMainbody_btnClear'
    clk_cancel_id = 'contentMainbody_btnCancel'
    clkonmanagedonot_id = 'contentMainbody_lnkbtnDoNotMailList'

    def __init__(self, driver):
        self.driver = driver

    def clickonseetingbtn(self):
        self.driver.find_element(By.XPATH, self.btn_clkonsettings_xpath).click()

    def clicknewbtn(self):
        self.driver.find_element(By.XPATH, self.btn_clicknew_xpath).click()

    def clickonmanagedodnotmaillist(self):
        self.driver.find_element(By.ID, self.clkonmanagedonot_id).click()

    def enterfirstname(self, fname):
        #self.driver.find_element(By.ID, self.txt_enterfname_id).clear()
        self.driver.find_element(By.ID, self.txt_enterfname_id).send_keys(fname)

    def entersecondname(self, lname):
        #self.driver.find_element(By.ID, self.txt_enterlaname_id).clear()
        self.driver.find_element(By.ID, self.txt_enterlaname_id).send_keys(lname)

    def enteraddress1(self, address1):
        #self.driver.find_element(By.ID, self.txt_enteradd1_id).clear()
        self.driver.find_element(By.ID, self.txt_enteradd1_id).send_keys(address1)

    def enteraddress2(self, address2):
        #self.driver.find_element(By.ID, self.txt_enteradd2_id).clear()
        self.driver.find_element(By.ID, self.txt_enteradd2_id).send_keys(address2)

    def entercity(self, city):
        #self.driver.find_element(By.ID, self.txt_entercityname_id).clear()
        self.driver.find_element(By.ID, self.txt_entercityname_id).send_keys(city)

    def enterstate(self, state):
        #self.driver.find_element(By.ID, self.txt_enterstatename_id).clear()
        self.driver.find_element(By.ID, self.txt_enterstatename_id).send_keys(state)

    def enterzip(self, zip):
        #self.driver.find_element(By.ID, self.txt_enterzipname_id).clear()
        self.driver.find_element(By.ID, self.txt_enterzipname_id).send_keys(zip)

    def clickonsave(self):
        self.driver.find_element(By.ID, self.clk_save_id).click()

    def clickonclear(self):
        self.driver.find_element(By.ID, self.clk_clear_id).click()

    def clickoncancel(self):
        self.driver.find_element(By.ID, self.clk_cancel_id).click()





