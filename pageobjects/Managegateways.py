from selenium.webdriver.common.by import By

class Managegateway:
    btn_clkonsettings_xpath = '//*[@id="header"]/div[2]/ul/li[7]/a/span'
    btn_clkonmanagepayment_id = 'contentMainbody_lnkbtnPaymentGateways'
    drp_clk_xpath = '//*[@id="pnlPayFlowDetails"]/div/div[2]/fieldset/div[1]/div[2]/div/div/a'
    drp_clkpay_xpath = '//*[@id="pnlPayFlowDetails"]/div/div[2]/fieldset/div[1]/div[2]/div/ul/li[1]/a'
    drp_clkautho_xpath = '//*[@id="pnlPayFlowDetails"]/div/div[2]/fieldset/div[1]/div[2]/div/ul/li[2]/a'
    pay_account_id = 'contentMainbody_txtAccountname'
    pay_user_id = 'contentMainbody_txtLoginOrUesrname'
    pay_pass_id = 'contentMainbody_txtTransactionKeyOrPassword'
    pay_vendor_id = 'contentMainbody_txtMerchantHashOrVender'
    pay_add_id = 'contentMainbody_btnSaveGateway'
    pay_clear_id = 'contentMainbody_btnCloseGateway'

    def __init__(self, driver):
        self.driver = driver

    def clickonseetingbtn(self):
        self.driver.find_element(By.XPATH, self.btn_clkonsettings_xpath).click()

    def clickonmanagepayment(self):
        self.driver.find_element(By.ID, self.btn_clkonmanagepayment_id).click()

    def clickdropdown(self):
        self.driver.find_element(By.XPATH, self.drp_clk_xpath).click()

    def clickpaypal(self):
        self.driver.find_element(By.XPATH, self.drp_clkpay_xpath).click()

    def clickauthorized(self):
        self.driver.find_element(By.XPATH, self.drp_clkautho_xpath).click()

    def enteraccountPaypal(self, acount):
        self.driver.find_element(By.ID, self.pay_account_id).send_keys(acount)

    def enterusername(self, username):
        self.driver.find_element(By.ID, self.pay_user_id).send_keys(username)

    def enterpassword(self, password):
        self.driver.find_element(By.ID, self.pay_pass_id).send_keys(password)

    def entervendorname(self, vendor):
        self.driver.find_element(By.ID, self.pay_vendor_id).send_keys(vendor)

    def clickadd(self):
        self.driver.find_element(By.ID, self.pay_add_id).click()

    def clickclear(self):
        self.driver.find_element(By.ID, self.pay_clear_id).click()

    def authorizeaccountname(self, account2):
        self.driver.find_element(By.ID, self.pay_account_id).send_keys(account2)

    def authorizelogin(self, login):
        self.driver.find_element(By.ID, self.pay_user_id).send_keys(login)

    def authorizetransactionkey(self, key):
        self.driver.find_element(By.ID, self.pay_pass_id).send_keys(key)

    def authorizemerchant(self, hash):
        self.driver.find_element(By.ID, self.pay_vendor_id).send_keys(hash)

    def authorizeadd(self):
        self.driver.find_element(By.ID, self.pay_add_id).click()

    def authorizeclear(self):
        self.driver.find_element(By.ID, self.pay_clear_id).clear()



