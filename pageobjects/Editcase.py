import time
from selenium.webdriver.common.by import By
class Serachcasesedit:

    btn_homemycontact_xpath="//div[@id='header']//a//span[text()='My Cases']"
    txt_searchtext_id="contentMainbody_usSearchControl1_txtSearchText"
    drp_clkdataset_xpath='//*[@id="contentMainbody_usSearchControl1_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/div/a'
    drp_seldatset_xpath = "//table[@class='mainForm simpletable']//tbody//ul//li//a"
    clksear = '//*[@id="contentMainbody_usSearchControl1_btnSubmit"]'
    clkonname = '//*[@id="contentMainbody_gvCases"]/tbody/tr[1]/td/div[1]/table/tbody/tr/td/h1/a'
    clkonedit = 'ucCaseInformationControl1_lnkBtncaseEdit'
    titlefield = '//*[@id="txtTitle"]'
    clkonmemofld = '//*[@id="txtdescription"]'
    clkonsave = '//*[@id="btnAddcase"]'
    clkonclr = 'btnClearCase'
    clkoncancel ='//*[@id="btnCancelCase"]'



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

    def clkserch(self):
        self.driver.find_element(By.XPATH, self.clksear).click()

    def clkonnam(self):
        self.driver.find_element(By.XPATH, self.clkonname).click()

    def clkedit(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.ID, self.clkonedit).click()



    def titlefiel(self, newname):
        self.driver.find_element(By.XPATH, self.titlefield).clear()
        self.driver.find_element(By.XPATH, self.titlefield).send_keys(newname)

    def clkonmem(self, newmem):
        self.driver.find_element(By.XPATH, self.clkonmemofld).clear()
        self.driver.find_element(By.XPATH, self.clkonmemofld).send_keys(newmem)

    def clkonsav(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clkonsave).click()


    def clkclr(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.ID, self.clkonclr).click()

    def clkoncan(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clkoncancel).click()


