from selenium.webdriver.common.by import By

class Block_list:
    clkonleads_xpath = '//*[@id="header"]/div[2]/ul/li[4]/a/span'
    clkonmanagecriminal_id = "contentMainbody_rpLeads_gdDataSets_1_lbDatasetAccess_1"
    clkonbloklist_xpath = '//*[@id="liBlockList"]/a'
    clkzipcode_xpath = '//*[@id="LeadsData"]/div/div[1]/div/input'
    clkselectall_xpath = '//*[@id="LeadsData"]/div/div[1]/a[1]'
    Clkondeselct_xpath = '//*[@id="LeadsData"]/div/div[1]/a[2]'

    def __init__(self, driver):
        self.driver = driver

    def clickonLeadsbtn(self):
        self.driver.find_element(By.XPATH, self.clkonleads_xpath).click()

    def clickonmanagecriminalbtn(self):
        self.driver.find_element(By.ID, self.clkonmanagecriminal_id).click()

    def clickonBlocklist(self):
        self.driver.find_element(By.XPATH, self.clkonbloklist_xpath).click()

    def clickonzipcode(self):
        self.driver.find_element(By.XPATH, self.clkzipcode_xpath).click()

    def clickonselectall(self):
        self.driver.find_element(By.XPATH, self.clkselectall_xpath).click()

    def clickondeselectalla(self):
        self.driver.find_element(By.XPATH, self.Clkondeselct_xpath).click()
