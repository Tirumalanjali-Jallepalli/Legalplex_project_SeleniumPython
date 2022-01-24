from selenium.webdriver.common.by import By


class CampaignSetlimits:
    lnk_campaignsetlimits_xpath='//*[@id="lnkbtnchange"]'
    txt_leadsperday_id="txtCampaignDailyCap"
    txt_leadsperweek_id="txtCampaignWeeklyCap"
    txt_leadspermounth_id="txtCampaignMonthlyCap"
    btn_savecampaignsetlimits_id="btnCampaignUpdateMailCap"

    def __init__(self, driver):
        self.driver = driver

    def clkonsetlimits(self):
        self.driver.find_element(By.XPATH, self.lnk_campaignsetlimits_xpath).click()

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
        self.driver.find_element(By.ID, self.btn_savecampaignsetlimits_id).click()


