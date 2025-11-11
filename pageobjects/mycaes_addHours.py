import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class AddHours:

    btn_homemycase_xpath="//div[@class='middleNav']//a//span[text()='My Cases']" #home button
    txt_searchname_id="contentMainbody_usSearchControl1_txtSearchText"  #search box
    drp_selelements_xpath = "//table[@class='mainForm simpletable']//ul//li//a[@href='#']"
    btn_search_id="contentMainbody_usSearchControl1_btnSubmit"
    all_elements_xpath="//table[@class='wrapText']//tbody//td//a"  #all elements related to your search

    ########## Add Hours Paths ##########
    btn_hoursbtn_xpath = '//*[@id="caseDetailsMenu"]/li[6]/a/span'
    btn_newbtn_xpath = '//*[@id="contentBody_lnkAddHoursSpent"]/span/span'
    sel_starttime_xpath='//*[@id="contentBody_txtStartDate"]'
    sel_endtime_xpath='//*[@id="contentBody_txtEndDate"]'

    txt_entStartHour_id = 'contentBody_txtStartHour'
    txt_entEndHour_id = 'contentBody_txtEndHour'
    drp_start_meridiem_id = "contentBody_ddlStartMeridiem"
    drp_end_meridiem_id = 'contentBody_ddlEndMeridian'
    clkHours_spent_save_id='contentBody_btnAddHoursSpent'
    clkHours_spent_cancel_id='contentBody_btnCancelHoursSpent'



    def __init__(self, driver):
        self.driver = driver

    def clkonhomemycase(self):
        self.driver.find_element(By.XPATH, self.btn_homemycase_xpath).click()

    def entnamonsearch(self, name):
        self.driver.find_element(By.ID, self.txt_searchname_id).send_keys(name)

    def seledataset(self, datasetname):
        self.driver.find_element(By.XPATH,
                                 '//*[@id="contentMainbody_usSearchControl1_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/div/a').click()
        time.sleep(2)
        elements = self.driver.find_elements(By.XPATH, self.drp_selelements_xpath)
        time.sleep(2)
        # print(elements)
        for ele in elements:
            if ele.text == datasetname:
                ele.click()
                break

    def clkonsearchbtn(self):
        self.driver.find_element(By.ID, self.btn_search_id).click()

    def clkonseacredname(self, name):
        all_names = self.driver.find_elements(By.XPATH, self.all_elements_xpath)
        for names in all_names:
            if names.text == name + " ":
                names.click()
                break

    def clkonhourssbtn(self):
        window_after = self.driver.window_handles[1] #for this code we have create Function and call whenever it's required.
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.btn_hoursbtn_xpath).click()

    def clkonnewbtn(self):
        self.driver.find_element(By.XPATH, self.btn_newbtn_xpath).click()

    # def selstartdatpicker1(self, dates):
    #     self.driver.find_element(By.ID, 'contentBody_txtStartDate').click()
    #     all_dates=self.driver.find_elements(By.XPATH, self.picker_starttime_xpath)
    #     for date in all_dates:
    #         if date.get_attribute("title") == dates:
    #             date.click()
    #             time.sleep(2)
    #             break
    def selstartdate(self, start_date):
        self.driver.find_element(By.XPATH, self.sel_starttime_xpath).clear()
        self.driver.find_element(By.XPATH, self.sel_starttime_xpath).send_keys(start_date)#03/20/2022

    def selenddate(self, end_date):
        self.driver.find_element(By.XPATH, self.sel_endtime_xpath).clear()
        self.driver.find_element(By.XPATH, self.sel_endtime_xpath).send_keys(end_date)#03/22/2022

    def entStartHour(self, start_hour):
        # h=self.driver.find_element(By.ID, self.txt_entStartHour_id).clear()
        # h.send_keys(Keys.TAB)
        # h.send_keys(start_hour)

        self.driver.find_element(By.ID, self.txt_entStartHour_id).send_keys(start_hour)

    def entEndHour(self, end_hour):
        self.driver.find_element(By.ID, self.txt_entStartHour_id).clear()
        self.driver.find_element(By.ID, self.txt_entStartHour_id).send_keys(end_hour)

    def sel_start_meridiem(self, text):
        select = Select(self.driver.find_element(By.ID, self.drp_start_meridiem_id))  # for first Am and Pm.
        select.select_by_visible_text(text)
        time.sleep(2)

    def sel_end_meridiem(self, text):
        select = Select(self.driver.find_element(By.ID, self.drp_end_meridiem_id))  # for first Am and Pm.
        select.select_by_visible_text(text)
        time.sleep(2)

    def clkOnSpentHours_Save(self):
        self.driver.find_element(By.ID, self.clkHours_spent_save_id).click()

    def clkOnSpentHours_Cancel(self):
        self.driver.find_element(By.ID, self.clkHours_spent_cancel_id).click()




