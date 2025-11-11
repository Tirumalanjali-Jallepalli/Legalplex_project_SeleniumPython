import time
from selenium.webdriver.common.by import By

class Settingseditnotification:

    btn_clkonsettings_xpath = '//*[@id="header"]/div[2]/ul/li[7]/a/span'
    btn_clkonmagnoti_xpath = '//*[@id="contentMainbody_lnkbtnemployeenotification"]'
    btn_clkonedit_xpath = "//div[@id='settingManageEmployeeNotifications']//tr//td//a[@class='edit']"
    txt_clkonfield_id = 'contentbody_txtSubscriptionEndpoint'
    btn_clkonsav_id = 'contentbody_btnSaveEmployeeNotification'
    btn_clkonmobileedit_xpath = "//div[@id='settingManageEmployeeNotifications']//tr//td//a[@class='edit']"
    txt_clkonfieldmobile_id = 'contentbody_txtSubscriptionEndpoint'
    btn_clksavmob_id = 'contentbody_btnSaveEmployeeNotification'

    def __init__(self, driver):
        self.driver = driver

    def clickonseetingbtn(self):
        self.driver.find_element(By.XPATH, self.btn_clkonsettings_xpath).click()

    def clickonmanagenotificationbtn(self):
        self.driver.find_element(By.XPATH, self.btn_clkonmagnoti_xpath).click()

    def clickoneditbtn(self):
        self.driver.find_element(By.XPATH, self.btn_clkonedit_xpath).click()

    def enteremail(self, email):
        self.driver.find_element(By.ID, self.txt_clkonfield_id).clear()
        self.driver.find_element(By.ID, self.txt_clkonfield_id).send_keys(email)

    def clickonsave(self):
        self.driver.find_element(By.ID, self.btn_clkonsav_id).click()

    def clickoneditmob(self):
        self.driver.find_element(By.XPATH, self.btn_clkonmobileedit_xpath).click()

    def entermobnumber(self, mobile):
        self.driver.find_element(By.ID, self.txt_clkonfieldmobile_id).clear()
        self.driver.find_element(By.ID, self.txt_clkonfieldmobile_id).send_keys(mobile)

    def clickonsavemob(self):
        self.driver.find_element(By.ID, self.btn_clksavmob_id).click()


