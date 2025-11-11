import time

from selenium.webdriver.common.by import By



class Vaccationschedular():

    btn_homeleads_xpath="//a[@href='leadslist']//span"   #clk on homepage leads button.
    btn_vaccationsch_id="contentMainbody_btnVacationScheduler"   #clk on vaacation schedular button
    txt_firdatetimepikerclk_id="contentbody_txtStartDate"  #clk on first picker
    txt_secdatetimepikerclk_id="contentbody_txtEndDate"     #clk on secound picker
    sele_firstdate_xpath="//div[@id='contentbody_ajxCalStartDate_days']//tbody//td//div"  #date of first picker xpath
    sele_seconddate_xpath="//div[@id='contentbody_ajxCalEndDate_days']//tbody//td//div"    #date of secound picker xpath
    sele_checkboxes_xpath="//input[@class='chkDatasets']"  # this check box belongs to all so, if you want any one perticular then go with list[2]
    btn_clear_css="input[class*=clear]"
    btn_save_id="contentbody_btnSave"
    btn_confirm_save_id="contentbody_btnYes"
    clkondelbtn = '//*[@id="divHistory"]/table/tbody/tr[2]/td[5]/a[2]'
    clkons = '//*[@id="contentbody_btnVacationSchedulerDeleteYes"]'
    clkoedt = '//*[@id="divHistory"]/table/tbody/tr[2]/td[5]/a[1]'




    def __init__(self, driver):
        self.driver = driver

    def clkonhomeleads(self):
        self.driver.find_element(By.XPATH, self.btn_homeleads_xpath).click()

    def clkonbtnvaccation(self):
        self.driver.find_element(By.ID, self.btn_vaccationsch_id).click()

    def sedateinfirstpicker(self, mounth, date):
        #self.driver.find_element(By.ID, self.txt_firdatetimepikerclk_id).clear()
        self.driver.find_element(By.ID, self.txt_firdatetimepikerclk_id).click()
        #//*[@id="contentbody_ajxCalStartDate_title"]
        self.selectmounth='//*[@id="contentbody_ajxCalStartDate_title"]'     #this xpath is belongs to all mounths
        while True:
            element = self.driver.find_element(By.XPATH, self.selectmounth)
            if element.text == mounth:
                element.click()
                break
            else:
                self.driver.find_element(By.ID, 'contentbody_ajxCalStartDate_nextArrow').click()

        mounthyear = self.driver.find_elements(By.XPATH, self.sele_firstdate_xpath)
        for ele in mounthyear:
            if ele.get_attribute("title") == date:
                ele.click()
                break
    def sedateinsecoundpicker(self,mounth,date):
        #self.driver.find_element(By.ID, self.txt_secdatetimepikerclk_id).clear()
        self.driver.find_element(By.ID, self.txt_secdatetimepikerclk_id).click()
        #//*[@id="contentbody_ajxCalEndDate_title"]
        self.selectmounth = '//*[@id="contentbody_ajxCalEndDate_title"]'  # this xpath is belongs to all mounths
        while True:
            element = self.driver.find_element(By.XPATH, self.selectmounth)
            if element.text == mounth:
                element.click()
                break
            else:
                #contentbody_ajxCalEndDate_nextArrow
                self.driver.find_element(By.ID, 'contentbody_ajxCalEndDate_nextArrow').click()
        mounthyear = self.driver.find_elements(By.XPATH, self.sele_seconddate_xpath)
        for ele in mounthyear:
            if ele.get_attribute("title") == date:
                ele.click()
                #print('given values is clicked')
                break

    def clkondeletebtn(self):
        self.driver.find_element(By.XPATH, self.clkondelbtn).click()

    def clickonyesbtn(self):
        self.driver.find_element(By.XPATH, self.clkons).click()

    def clickonedit(self):
        self.driver.find_element(By.XPATH, self.clkoedt).click()




    def selecheckboxes(self):
        self.all_checkboxes=self.driver.find_elements(By.XPATH, self.sele_checkboxes_xpath)
        for checkbox in self.all_checkboxes:
            checkbox.click()


    def clkonclear(self):
        self.driver.find_element(By.CSS_SELECTOR,self.btn_clear_css).click()

    def clkonsave(self):
        self.driver.find_element(By.ID, self.btn_save_id).click()

    def clkonconfirm(self):
        self.driver.find_element(By.ID, self.btn_confirm_save_id).click()











