from selenium.webdriver.common.by import By


class LeadsSetlimits:
    lnk_leadssetlimits_id='lnkChange'
    txt_leadsperday_id="txtDailyCap"
    txt_leadsperweek_id="txtWeeklyCap"
    txt_leadspermounth_id="txtMonthlyCap"
    btn_saveleadssetlimits_id="btnUpdateMailCap"

    def __init__(self, driver):
        self.driver = driver

    def clkonsetlimits(self):
        self.driver.find_element(By.ID, self.lnk_leadssetlimits_id).click()

    def entleadsperday(self, value):
        self.driver.find_element(By.ID, self.txt_leadsperday_id).clear()
        self.driver.find_element(By.ID, self.txt_leadsperday_id).send_keys(value)

    def entleadsperweek(self, value):
        self.driver.find_element(By.ID, self.txt_leadsperweek_id).clear()
        self.driver.find_element(By.ID, self.txt_leadsperweek_id).send_keys(value)

    def entleadspermouth(self, value):
        self.driver.find_element(By.ID, self.txt_leadspermounth_id).clear()
        self.driver.find_element(By.ID, self.txt_leadspermounth_id).send_keys(value)

    def clkonsave(self):
        self.driver.find_element(By.ID, self.btn_saveleadssetlimits_id).click()


