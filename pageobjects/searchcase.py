from selenium import webdriver
import pytest
from selenium.webdriver.common.by import By


class Searchcase:
    btn_searcbtn_xpath='//*[@id="ucMainMenuControl_lnkbtnSearch"]/span'
    # btn_searchbtn_xpath = '//*[@id="header"]/div[2]/ul/li[2]/a/span'

    search_searchbox_id="contentMainbody_usSearchControl11_txtSearchText"
    mdropdown_dataset_xpath='//*[@id="contentMainbody_usSearchControl11_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/div/a'
    sdropdown_dataset_xpath="//table[@class='mainForm simpletable']//tbody//ul//li//a[@href='#']"#............
    clkon_search_btn_id='contentMainbody_usSearchControl11_btnSubmit'

    # #this class variables belongs to Tc009 testcase
    # // *[ @ id = "contentMainbody_gvSearch"] / tbody / tr[1] / td / div[1] / h1 / a
    list_allelements_xpath="//table[@id='contentMainbody_gvSearch']//tbody//td//a[@href]"
    # btn_addtoclient_xpath="//a//span[text()='Add to Clients']"
    # //*[@id="lnkbtnAddClient"]/span
    btn_adclient_xpath = "//div[@class='cd-menu']//ul//li//a//span"

    def __init__(self,driver):
        self.driver = driver

    def clkonsear(self):
        # self.driver.find_element(By.XPATH, self.btn_searchbtn_xpath).click()
        self.driver.find_element(By.XPATH, self.btn_searcbtn_xpath).click()

    def txtsearchbox(self, dataset):
        self.driver.find_element(By.ID, self.search_searchbox_id).clear()
        self.driver.find_element(By.ID, self.search_searchbox_id).send_keys(dataset)

    def clkonsearchbtn(self):
        self.driver.find_element(By.ID, self.clkon_search_btn_id).click()

    def mdrpdataset(self):
        self.driver.find_element(By.XPATH, self.mdropdown_dataset_xpath).click()

    def sdrpdataset(self,dataset):
        datasets=self.driver.find_elements(By.XPATH,self.sdropdown_dataset_xpath)
        for data in datasets:
            print(data.text)
            if data.text==dataset:
                data.click()
                break

    # this functions belongs to tc_009 testcase.
    def clkonelement(self, name):
        all_name = self.driver.find_elements(By.XPATH, self.list_allelements_xpath)
        for slecname in all_name:
            if slecname.text == name:   #'EDWARD J NEAN '
                slecname.click()
                break

    def clkonadd(self):
        self.driver.find_element(By.XPATH, self.btn_adclient_xpath).click()


