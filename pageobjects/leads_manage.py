import time

from selenium.webdriver.common.by import By
class LeadsManage:

    btn_clkLeads_xpath='//*[@id="header"]/div[2]/ul/li[4]/a/span'
    btn_clkonManage_id='contentMainbody_rpLeads_gdDataSets_1_lbDatasetAccess_1'
    clkonSelectAll_xpath='//*[@id="Counties-SelectAll"]/a[1]'
    clkon_DeSelectAll_xpath='//*[@id="Counties-SelectAll"]/a[2]'

    clkonViolations_xpath='//*[@id="liViolations"]/a'
    clkonatlantic_xpath='//*[@id="LeadsData"]/div/div[1]/h5/span'

    All_loc_xpath="//div[@class='acc']//div//h5//span"
    All_loc_SelectAll_xpath="//div[@class='acc']//a[@class='court-selectall']"
    All_loc_DeSelectAll_xpath="//div[@class='acc']//a[@class='court-deselectall']"


    def __init__(self, driver):
        self.driver = driver

    def clkLeadsbtn(self):
        self.driver.find_element(By.XPATH, self.btn_clkLeads_xpath).click()

    def clkonManage(self):
        self.driver.find_element(By.ID, self.btn_clkonManage_id).click()

    def clkSelectAll(self):
        self.driver.find_element(By.XPATH, self.clkonSelectAll_xpath).click()

    def clkDeSelectAll(self):
        self.driver.find_element(By.XPATH, self.clkon_DeSelectAll_xpath).click()

    def clkLocation(self, loc):
            all_loc = self.driver.find_elements(By.XPATH, self.All_loc_xpath)
            for names in all_loc:
                print(names.text)
                if names.text == loc:
                    names.click()
                    break


    def clickAtlantic(self):
        self.driver.find_element(By.XPATH, self.clkonatlantic_xpath).click()
        time.sleep(2)
        select_all_Atlantic='//*[@id="LeadsData"]/div/div[2]/div[1]/a[1]'
        de_select_all_Atlantic='//*[@id="LeadsData"]/div/div[2]/div[1]/a[2]'
        self.driver.find_element(By.XPATH, select_all_Atlantic).click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, de_select_all_Atlantic).click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clkonatlantic_xpath).click()
        time.sleep(2)




