from selenium.webdriver.common.by import By

class Print_mail:

    clkonleads_xpath = '//*[@id="header"]/div[2]/ul/li[4]/a/span'
    clkonmanagecriminal_id = "contentMainbody_rpLeads_gdDataSets_1_lbDatasetAccess_1"
    Clklonprintandmail_xpath = '//*[@id="liPrintAndMail"]/a'
    clkletter_onblackandwhiteradio_xpath = '//*[@id="LeadsData"]/div/div[3]/div[1]/div[2]/input[2]'
    clkletter_oncolour_xpath = '//*[@id="LeadsData"]/div/div[3]/div[1]/div[2]/input[1]'
    clkenvolope_blackandwhite_xpath = '//*[@id="LeadsData"]/div/div[5]/div[1]/div[2]/input[2]'
    clkenvolope_colour_xpath = '//*[@id="LeadsData"]/div/div[5]/div[1]/div[2]/input[1]'

    def __init__(self, driver):
        self.driver = driver

    def clickonLeadsbtn(self):
        self.driver.find_element(By.XPATH, self.clkonleads_xpath).click()

    def clickonmanagecriminalbtn(self):
        self.driver.find_element(By.ID, self.clkonmanagecriminal_id).click()

    def clickonPrintandmailbtn(self):
        self.driver.find_element(By.XPATH, self.Clklonprintandmail_xpath).click()

    def clickonblack_and_white_letterr(self):
        self.driver.find_element(By.XPATH, self.clkletter_onblackandwhiteradio_xpath).click()

    def clickon_colour_Letter(self):
        self.driver.find_element(By.XPATH, self.clkletter_oncolour_xpath).click()

    def clickonblack_and_white_envolope(self):
        self.driver.find_element(By.XPATH, self.clkenvolope_blackandwhite_xpath).click()

    def clickon_colour_Envolope(self):
        self.driver.find_element(By.XPATH, self.clkenvolope_colour_xpath).click()


