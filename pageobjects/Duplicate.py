import string
import random
from selenium.webdriver.common.by import By

class Duplicates:
    clkonleads_xpath = '//*[@id="header"]/div[2]/ul/li[4]/a/span'
    clkonmanagecriminal_id = "contentMainbody_rpLeads_gdDataSets_1_lbDatasetAccess_1"
    Clkonduplicatebtn_xpath = '//*[@id="lnkCloneBatch"]/span'
    clkontextfield_Duplicate_id = 'txtCloneBatchName'
    clkonsave_duplicate_id = 'btnCloneBatchSave'


    def __init__(self, driver):
        self.driver = driver

    def clickonLeadsbtn(self):
        self.driver.find_element(By.XPATH, self.clkonleads_xpath).click()

    def clickonmanagecriminalbtn(self):
        self.driver.find_element(By.ID, self.clkonmanagecriminal_id).click()

    def clickonDuplicatebtn(self):
        self.driver.find_element(By.XPATH, self.Clkonduplicatebtn_xpath).click()

    # def EnterDuplicatename(self, duplicate):
    #     self.driver.find_element(By.XPATH, self.clkontextfield_Duplicate_id).Send_keys(duplicate)

    def EnterDuplicatename(self):
        self.name=''.join(random.choice(string.ascii_lowercase)for x in range(6))
        self.driver.find_element(By.ID, self.clkontextfield_Duplicate_id).send_keys(self.name)

    def clickonsave(self):
        self.driver.find_element(By.ID, self.clkonsave_duplicate_id).click()

