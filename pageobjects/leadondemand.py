from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class LeadOnDemand:
    btn_leadondemand_id = "contentMainbody_btnLeadsOnDemand"
    drop_dataset_xpath = "//select[@id='contentMainbody_ddlDatasets']/option"
    drop_from_xpath = "//select[@id='contentMainbody_ddlDays']/option"
    check_agree_id = "chkAgree"
    btn_ge_leads_id="contentMainbody_btnLeadsDemandGet"
    btn_confirm_no_id="contentMainbody_btnFirmNo"
    btn_confirm_yes_id="contentMainbody_btnFirmYes"

    def __init__(self, driver):
        self.driver = driver

    def leadondemand(self):
        self.driver.find_element(By.ID, self.btn_leadondemand_id).click()

    def drop_dataset_i(self, value):
        self.dro = self.driver.find_elements(By.XPATH, self.drop_dataset_xpath)
        print(len(self.dro))
        for ele in self.dro:
            if ele.text == value:
                ele.click()
                break
            else:
                print('value not found')

    def drop_fro_i(self, dat):
        self.fo=self.driver.find_elements(By.XPATH, self.drop_from_xpath)
        for ele in self.fo:
            if ele.text == dat:
                ele.click()
                break

    def check_agree_i(self):
        self.driver.find_element(By.ID, self.check_agree_id).click()


    def clik_o_leds(self):
        self.driver.find_element(By.ID, self.btn_ge_leads_id).click()


    def clk_on_confirm(self):
        self.driver.find_element(By.ID, self.btn_confirm_yes_id).click()


