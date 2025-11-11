from selenium import webdriver
from selenium.webdriver.common.by import By
import random
import string



class AddCampaign:
    btn_homeleads_xpath="//div[@id='topmenubar']//a[@href='leadslist']//span"
    lnk_njtrafficmanage_id="contentMainbody_rpLeads_gdDataSets_1_lbDatasetAccess_0"
    lnk_addnewcampaign_xpath="//a[@id='lnkAddBatch']"
    txt_newcampaignname_id="txtBatchName"
    btn_campaignsave_id="btnAddBatch"
    clkondele = '//*[@id="lnkDeleteBatch"]/span'
    clkontextfld = 'txtDeleteBatch'
    clkondltbtn = 'btnDeleteBatch'

    def __init__(self, driver):
        self.driver = driver

    def clkonhomelead(self):
        self.driver.find_element(By.XPATH,self.btn_homeleads_xpath).click()

    def clkonmanage(self):
        self.driver.find_element(By.ID, self.lnk_njtrafficmanage_id).click()

    def clkonnewcampaign(self):
        self.driver.find_element(By.XPATH, self.lnk_addnewcampaign_xpath).click()

    def entcampaignnam(self):
        self.name=''.join(random.choice(string.ascii_lowercase)for x in range(8))
        self.driver.find_element(By.ID, self.txt_newcampaignname_id).send_keys(self.name)

    def clkdelete(self):
        self.driver.find_element(By.XPATH, self.clkondele).click()

    def entertextfld(self, detd):
        self.driver.find_element(By.ID, self.clkontextfld).send_keys(detd)

    def clkdtd(self):
        self.driver.find_element(By.ID, self.clkondltbtn).click()

    def campaignsav(self):
        self.driver.find_element(By.ID,self.btn_campaignsave_id).click()