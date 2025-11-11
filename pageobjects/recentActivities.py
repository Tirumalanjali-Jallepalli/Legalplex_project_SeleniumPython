from selenium.webdriver.common.by import By
import time

class recentactivities:
    clkonrecent_x = '//*[@id="container"]/a'
    clkonfirstdropdown_x = '//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[1]/td/div/div/div/a'
    selectfromdropdown_x = "//div[@class='jqTransformSelectWrapper']//ul//li//a"
    clkonsenddw_x = '//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[2]/td/div/div/div/a'
    selectfromseconddropdown_x = "//div[@class='jqTransformSelectWrapper']//ul//li"
    #clkonthid = '//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[3]/td/div/div/div/a'
    #//*[@id="contentLeftBody_ddlAction"]
    clkonthid = '//*[@id="contentLeftBody_ddlAction"]'
    #'//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[3]/td/div'
    selectfromthirddropdown_x = "//select[@id='contentLeftBody_ddlAction']//option"
    #//select[@id='contentLeftBody_ddlAction']//option
    clksearch='contentLeftBody_btnGetActivities'

    def __init__(self, driver):
        self.driver = driver

    def clickonrecent(self):
        self.driver.find_element(By.XPATH, self.clkonrecent_x).click()

    def selectfirst(self, dataset):
        self.driver.find_element(By.XPATH, self.clkonfirstdropdown_x).click()
        time.sleep(1)
        datasets = self.driver.find_elements(By.XPATH, self.selectfromdropdown_x)
        for data in datasets:
            if data.text == dataset:
                data.click()
                break
    def selectsecond(self, dataset2):
        self.driver.find_element(By.XPATH, self.clkonsenddw_x).click()
        time.sleep(1)
        datasets = self.driver.find_elements(By.XPATH, self.selectfromdropdown_x)
        for data in datasets:
            if data.text == dataset2:
                data.click()
                break
    def selectthird(self, dataset3):
        self.driver.find_element(By.XPATH, self.clkonthid).click()
        time.sleep(5)
        datasets = self.driver.find_elements(By.XPATH, self.selectfromthirddropdown_x)
        time.sleep(2)
        for data in datasets:
            print(data.text)
            if data.text == dataset3:
                data.click()
                break


    def clickonsearch(self):
        self.driver.find_element(By.ID, self.clksearch).click()
