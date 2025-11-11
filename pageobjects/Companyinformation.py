from selenium.webdriver.common.by import By

class company_information:

    clkonsettings_xpath = '//*[@id="header"]/div[2]/ul/li[7]/a/span'
    clkoncompanyinformation_id = 'contentMainbody_lnkbtnCompanyInfo'
    enter_nameid = 'contentbody_txtFirmName'
    enter_address1_id = 'contentbody_txtFirmAddressLine1'
    enteraddress2_id = 'contentbody_txtFirmAddressLine2'
    entercity_id = 'contentbody_txtFirmCity'
    enterstate_id = 'contentbody_txtFirmState'
    enterzip_id = 'contentbody_txtFirmZIP'
    entercountry_id = 'contentbody_txtFirmCountry'
    enterofficephone_id = 'contentbody_txtFirmOfficePhone1'
    clkonsav_id = 'contentbody_btnFirmUpdate'
    clkonclr_id = 'contentbody_btnClear'
    clkoninedbreak_xpath = '//*[@id="valid"]/div[3]/div[2]/div[1]/div/div/div/a[2]'
    clkonlogoytbttn_xpath = '//*[@id="topNav"]/div/div/div[2]/ul/li[2]/a/span'

    def __init__(self, driver):
        self.driver = driver

    def clickonseetingbtn(self):
        self.driver.find_element(By.XPATH, self.clkonsettings_xpath).click()

    def clickoncompanyinformationbtn(self):
        self.driver.find_element(By.ID, self.clkoncompanyinformation_id).click()

    def entername(self, name):
        self.driver.find_element(By.ID, self.enter_nameid).clear()
        self.driver.find_element(By.ID, self.enter_nameid).send_keys(name)

    def enteraddress1(self, address1):
        self.driver.find_element(By.ID, self.enter_address1_id).clear()
        self.driver.find_element(By.ID, self.enter_address1_id).send_keys(address1)

    def enteraddress2(self, address2):
        self.driver.find_element(By.ID, self.enteraddress2_id).clear()
        self.driver.find_element(By.ID, self.enteraddress2_id).send_keys(address2)

    def entercity(self, city):
        self.driver.find_element(By.ID, self.entercity_id).clear()
        self.driver.find_element(By.ID, self.entercity_id).send_keys(city)

    def enterstate(self, state):
        self.driver.find_element(By.ID, self.enterstate_id).clear()
        self.driver.find_element(By.ID, self.enterstate_id).send_keys(state)

    def enterzip(self, zip):
        self.driver.find_element(By.ID, self.enterzip_id).clear()
        self.driver.find_element(By.ID, self.enterzip_id).send_keys(zip)

    def entercountry(self, country):
        self.driver.find_element(By.ID, self.entercountry_id).clear()
        self.driver.find_element(By.ID, self.entercountry_id).send_keys(country)

    def enterofficephonenumber(self, officenum):
        self.driver.find_element(By.ID, self.enterofficephone_id).clear()
        self.driver.find_element(By.ID, self.enterofficephone_id).send_keys(officenum)

    def clickonsave(self):
        self.driver.find_element(By.ID, self.clkonsav_id).click()

    def clickonclear(self):
        self.driver.find_element(By.ID, self.clkonclr_id).click()

    def clickonineedbreakbtn(self):
        self.driver.find_element(By.XPATH, self.clkoninedbreak_xpath).click()

    def clickonlogoutbtn(self):
        self.driver.find_element(By.XPATH, self.clkonlogoytbttn_xpath).click()