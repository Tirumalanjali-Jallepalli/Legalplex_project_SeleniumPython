from selenium.webdriver.common.by import By

class Violations:

    clkonleads_xpath = '//*[@id="header"]/div[2]/ul/li[4]/a/span'
    clkonmanagecriminal_id = "contentMainbody_rpLeads_gdDataSets_1_lbDatasetAccess_1"
    clkonviolat_xpath = '//*[@id="liViolations"]/a'
    clkonselectal_xpath = '//*[@id="LeadsData"]/div/div[1]/a[1]'
    clkondeselect_xpath = '//*[@id="LeadsData"]/div/div[1]/a[2]'

    def __init__(self, driver):
        self.driver = driver

    def clickonLeadsbtn(self):
        self.driver.find_element(By.XPATH, self.clkonleads_xpath).click()

    def clickonmanagecriminalbtn(self):
        self.driver.find_element(By.ID, self.clkonmanagecriminal_id).click()

    def clickonviolationsbtn(self):
        self.driver.find_element(By.XPATH, self.clkonviolat_xpath).click()

    def clickonselectallbtn(self):
        #self.driver.find_element(By.XPATH, self.clkonselectal_xpath).clear()
        self.driver.find_element(By.XPATH, self.clkonselectal_xpath).click()

    def clickondeleteallbtn(self):
        #self.driver.find_element(By.XPATH, self.clkondeselect_xpath).clear()
        self.driver.find_element(By.XPATH, self.clkondeselect_xpath).click()





