import time

from selenium.webdriver.common.by import By
class Addschedule:

    btn_homemycontact_xpath="//div[@id='header']//a//span[text()='My Cases']"
    txt_searchtext_id="contentMainbody_usSearchControl1_txtSearchText"
    drp_clkdataset_xpath='//*[@id="contentMainbody_usSearchControl1_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/div/a'
    drp_seldatset_xpath = "//table[@class='mainForm simpletable']//tbody//ul//li//a"
    clksear = '//*[@id="contentMainbody_usSearchControl1_btnSubmit"]'
    clkonname = '//*[@id="contentMainbody_gvCases"]/tbody/tr[1]/td/div[1]/table/tbody/tr/td/h1/a'
    clkonpaymt = '//*[@id="caseDetailsMenu"]/li[5]/a/span'
    clkonnew = '//*[@id="lnkAddFuturePayment"]/span'
    clkonamt_id = 'txtFuturePaymentAmount'
    clkondatepic_id = 'txtFuturePaymentDate'
    clkonnote = 'txtFuturePaymentNote'
    clkonsave = 'btnFuturePaymentAdd'
    clkoncle = 'btnFuturePaymentClear'
    clkclose = 'btnFuturePaymentClose'
    clktoday = '//*[@id="header"]/div[2]/ul/li[1]/a/span'

    def __init__(self, driver):
        self.driver = driver

    def clkonmycses(self):
        self.driver.find_element(By.XPATH, self.btn_homemycontact_xpath).click()

    def entsearname(self, dataset):
        self.driver.find_element(By.ID, self.txt_searchtext_id).clear()
        self.driver.find_element(By.ID, self.txt_searchtext_id).send_keys(dataset)

    def seledataset(self, dataset):
        self.driver.find_element(By.XPATH, self.drp_clkdataset_xpath).click()
        time.sleep(1)
        datasets = self.driver.find_elements(By.XPATH, self.drp_seldatset_xpath)
        for data in datasets:
            if data.text == dataset:
                data.click()
                break

    def clkserch(self):
        self.driver.find_element(By.XPATH, self.clksear).click()

    def clkonnam(self):
        self.driver.find_element(By.XPATH, self.clkonname).click()

    def clkonnpay(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clkonpaymt).click()

    def clickonnew(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clkonnew).click()

    def clickonamt(self, amount):
        self.driver.find_element(By.ID, self.clkonamt_id).send_keys(amount)

    def clickondate(self, date):
        self.driver.find_element(By.ID, self.clkondatepic_id).clear()
        self.driver.find_element(By.ID, self.clkondatepic_id).send_keys(date)

    def clickonnote(self, note):
        self.driver.find_element(By.ID, self.clkonnote).send_keys(note)

    def clksave(self):
        self.driver.find_element(By.ID, self.clkonsave).click()

    def clkclear(self):
        self.driver.find_element(By.ID, self.clkoncle).click()

    def clkonclose(self):
        self.driver.find_element(By.ID, self.clkclose).click()

    def clktodaybtn(self):
        window_after = self.driver.window_handles[0]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clktoday).click()
