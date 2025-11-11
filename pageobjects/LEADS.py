from selenium.webdriver.common.by import By


class leads():
    clkolead = '//*[@id="Topheader"]/div[2]/ul/li[4]/a/span'
    clkomage = 'contentMainbody_rpLeads_gdDataSets_1_lbDatasetAccess_2'
    clkoloca = '//*[@id="liTowns"]/a'
    clkoatlan = '//*[@id="LeadsData"]/div/div[1]/h5/span'
    clkonbeauna = '//*[@id="LeadsData"]/div/div[2]/div[2]/div[4]/input'
    clkoatalntic = '//*[@id="LeadsData"]/div/div[2]/div[2]/div[2]/input'
    clkbergencout = '//*[@id="LeadsData"]/div/div[3]/h5/span'
    clkselal = '//*[@id="LeadsData"]/div/div[4]/div[1]/a[1]'

    def __init__(self, driver):
        self.driver = driver

    def clickonleads(self):
        self.driver.find_element(By.XPATH, self.clkolead).click()

    def clkonmanage(self):
        self.driver.find_element(By.ID, self.clkomage).click()

    def clkonlocation(self):
        self.driver.find_element(By.XPATH, self.clkoloca).click()

    def clkonatlantic(self):
        self.driver.find_element(By.XPATH, self.clkoatlan).click()

    def clkonbeau(self):
        self.driver.find_element(By.XPATH, self.clkonbeauna).click()

    def clkonatal(self):
        self.driver.find_element(By.XPATH, self.clkoatalntic).click()

    def clkonburgen(self):
        self.driver.find_element(By.XPATH, self.clkbergencout).click()

    def clickselect(self):
        self.driver.find_element(By.XPATH, self.clkselal).click()
