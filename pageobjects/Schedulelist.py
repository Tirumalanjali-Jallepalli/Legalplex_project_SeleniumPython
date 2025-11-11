from selenium.webdriver.common.by import By
import time

class schedulepayment:

    clkschedul_x = '//*[@id="container"]/div[4]/div[1]/a'

    clkdopdow_x = '//*[@id="container"]/div/div[1]/div/div/div/a'

    slefromdrop =  "//div[@class='jqTransformSelectWrapper']//ul//li"

    def __init__(self, driver):
        self.driver = driver

    def clkschedulebtn(self):
        self.driver.find_element(By.XPATH, self.clkschedul_x).click()

    # def clkdropdownlist(self):
    #     self.driver.find_element(By.XPATH, self.clkdopdow_x).click()
    #
    # def slectfromdropdown(self, datevalue):
    #     all_dates = self.driver.find_elements(By.XPATH, self.slefromdrop)
    #     for date in all_dates:
    #         if date.text == datevalue:
    #             date.click()
    #             break
    def selectnam(self, dataset):
        self.driver.find_element(By.XPATH, self.clkdopdow_x).click()
        time.sleep(1)
        datasets = self.driver.find_elements(By.XPATH, self.slefromdrop)
        for data in datasets:
            if data.text == dataset:
                data.click()
                break


