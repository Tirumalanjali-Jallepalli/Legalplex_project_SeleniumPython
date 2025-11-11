import time

from selenium.webdriver.common.by import By
class SerachcaseinMycont:
    btn_homemycontact_xpath="//div[@id='header']//a//span[text()='My Cases']"
    txt_searchtext_id="contentMainbody_usSearchControl1_txtSearchText"
    drp_clkdataset_xpath='//*[@id="contentMainbody_usSearchControl1_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/div/a'
    #//select[@id='contentMainbody_usSearchControl1_ddlSearchType']//option
    #drp_seldatset_xpath="//table[@class='mainForm simpletable']//select[@id='contentMainbody_usSearchControl1_ddlSearchType']//option"
    drp_seldatset_xpath = "//table[@class='mainForm simpletable']//tbody//ul//li//a"
    btn_savebtn_id="contentMainbody_usSearchControl1_btnSubmit"
    drp_casestatus_xpath='//*[@id="container"]/div[2]/div[2]/table/tbody/tr[1]/td[1]/div/div/a'
    drp_casecreate_employee_xpath='//*[@id="container"]/div[2]/div[2]/table/tbody/tr[1]/td[2]/div/div/a'
    drp_alltime_xpath='//*[@id="container"]/div[2]/div[2]/table/tbody/tr[2]/td[2]/div/div/a'

    def __init__(self, driver):
        self.driver = driver

    def clkonmycontact(self):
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

    def selecasestatus(self, dataset):
        self.driver.find_element(By.XPATH, self.drp_casestatus_xpath).click()
        time.sleep(1)
        datasets = self.driver.find_elements(By.XPATH, self.drp_seldatset_xpath)
        for data in datasets:
            if data.text == dataset:
                data.click()
                break
    def casecreatempname(self, dataset):
        self.driver.find_element(By.XPATH, self.drp_casecreate_employee_xpath).click()
        time.sleep(1)
        datasets = self.driver.find_elements(By.XPATH, self.drp_seldatset_xpath)
        for data in datasets:
            if data.text == dataset:
                data.click()
                break

    def clkonalltimedrp(self, dataset):
        self.driver.find_element(By.XPATH, self.drp_alltime_xpath).click()
        time.sleep(1)
        datasets = self.driver.find_elements(By.XPATH, self.drp_seldatset_xpath)
        for data in datasets:
            if data.text == dataset:
                data.click()
                break

    def clkonsave(self):
        self.driver.find_element(By.ID, self.btn_savebtn_id).click()









