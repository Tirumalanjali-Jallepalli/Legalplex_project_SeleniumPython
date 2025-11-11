import time
from selenium.webdriver.common.by import By


class NewCaseslist:
    clk_report_xpath = "//*[@id='header']/div[2]/ul/li[5]/a/span"
    drp_maindropdown_xpath = "//*[@id='contentLeftBody_UpdatePanel2']/table/tbody/tr[1]/td/div/div/div/a"
    drp_upmpay_xpath = '//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[1]/td/div/div/ul/li[1]/a'
    drp_paymentcoll_xpath = '//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[1]/td/div/div/ul/li[2]/a'
    drp_newcaselst_xpath = '//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[1]/td/div/div/ul/li[3]/a'
    drp_newcaseline_xpath= '//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[1]/td/div/div/ul/li[4]/a'
    drp_paymentcollline_xpath = '//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[1]/td/div/div/ul/li[5]/a'
    drp_clientsemail_xpath = '//*[@id="contentLeftBody_UpdatePanel2"]/table/tbody/tr[1]/td/div/div/ul/li[6]/a'
    btn_getreprt_id = '//*[@id="contentLeftBody_btnGetReport"]'
    btn_csrpts = 'contentLeftBody_btnExportReport'
    clk_firdatetimepikerclk_id = "contentLeftBody_txtFromDate"  # clk on first picker
    clk_secdatetimepikerclk_id = "contentLeftBody_txtToDate"  # clk on secound picker
    sele_firstdate_id = "//div[@id='contentLeftBody_ajxFromDateCalendar_days']//tbody//td//div"  # date of first picker xpath
    sele_seconddate_id = "//div[@id='contentLeftBody_ajxToDateCalendar_days']//tbody//td//div"  # date of secound picker xpath

    def __init__(self, driver):
        self.driver = driver

    # def clkstartpicker(self):
    #     self.driver.find_element(By.ID, self.clk_firdatetimepikerclk_id).click()

    def clkonreportsbtn(self):
        self.driver.find_element(By.XPATH, self.clk_report_xpath).click()

    def clkondropdownlist(self):
        self.driver.find_element(By.XPATH, self.drp_maindropdown_xpath).click()
        time.sleep(5)

    def clkonsubdrp1(self, input):
        if input == "Upcoming Payments (List)":
            self.setitem = self.driver.find_element(By.XPATH, self.drp_upmpay_xpath)

        elif input == "Payments Collected (List)":
            self.setitem = self.driver.find_element(By.XPATH, self.drp_paymentcoll_xpath)

        elif input == "New Cases (List)":
            self.setitem = self.driver.find_element(By.XPATH, self.drp_newcaselst_xpath)

        elif input == "New Cases (Line)":
            self.setitem = self.driver.find_element(By.XPATH, self.drp_newcaseline_xpath)

        elif input == "Payments Collected (Line)":
            self.setitem = self.driver.find_element(By.XPATH, self.drp_paymentcollline_xpath)

        else:
            self.setitem = self.driver.find_element(By.XPATH, self.drp_clientsemail_xpath)
            time.sleep(5)

        self.setitem.click()

    def dynamicdatepic1(self, mounth, date):
        self.driver.find_element(By.ID, self.clk_firdatetimepikerclk_id).click()
        #//*[@id="contentbody_ajxCalStartDate_title"]
        self.selectmounth='//*[@id="contentLeftBody_ajxFromDateCalendar_title"]'     #this xpath is belongs to all mounths
        while True:
            element = self.driver.find_element(By.XPATH, self.selectmounth)
            if element.text == mounth:
                element.click()
                break
            else:
                self.driver.find_element(By.XPATH, '//*[@id="contentLeftBody_ajxFromDateCalendar_nextArrow"]').click()

        mounthyear = self.driver.find_elements(By.XPATH, self.sele_firstdate_id)
        for ele in mounthyear:
            if ele.get_attribute("title") == date:
                ele.click()
                break
    def dynamicdatepicker2(self,mounth,date):
        self.driver.find_element(By.ID, self.clk_secdatetimepikerclk_id).click()
        #//*[@id="contentbody_ajxCalEndDate_title"]
        self.selectmounth = '//*[@id="contentLeftBody_ajxToDateCalendar_title"]'  # this xpath is belongs to all mounths
        while True:
            element = self.driver.find_element(By.XPATH, self.selectmounth)
            if element.text == mounth:
                element.click()
                break
            else:
                #contentbody_ajxCalEndDate_nextArrow
                self.driver.find_element(By.ID, 'contentLeftBody_ajxToDateCalendar_nextArrow').click()
        mounthyear = self.driver.find_elements(By.XPATH, self.sele_seconddate_id)
        for ele in mounthyear:
            if ele.get_attribute("title") == date:
                ele.click()
                #print('given values is clicked')
                break

    # def dynamicdatepic3(self, mounth, date):
    #     self.driver.find_element(By.ID, self.clk_firdatetimepikerclk_id).click()
    #     #//*[@id="contentbody_ajxCalStartDate_title"]
    #     self.selectmounth='//*[@id="contentLeftBody_ajxFromDateCalendar_title"]'     #this xpath is belongs to all mounths
    #     while True:
    #         element = self.driver.find_element(By.XPATH, self.selectmounth)
    #         if element.text == mounth:
    #             element.click()
    #             break
    #         else:
    #             self.driver.find_element(By.ID, 'contentLeftBody_ajxFromDateCalendar_nextArrow').click()
    #
    #     mounthyear = self.driver.find_elements(By.XPATH, self.sele_firstdate_id)
    #     for ele in mounthyear:
    #         if ele.get_attribute("title") == date:
    #             ele.click()
    #             break
    # def dynamicdatepicker4(self,mounth,date):
    #     self.driver.find_element(By.ID, self.clk_secdatetimepikerclk_id).click()
    #     #//*[@id="contentbody_ajxCalEndDate_title"]
    #     self.selectmounth = '//*[@id="contentLeftBody_ajxToDateCalendar_title"]'  # this xpath is belongs to all mounths
    #     while True:
    #         element = self.driver.find_element(By.XPATH, self.selectmounth)
    #         if element.text == mounth:
    #             element.click()
    #             break
    #         else:
    #             #contentbody_ajxCalEndDate_nextArrow
    #             self.driver.find_element(By.ID, 'contentLeftBody_ajxToDateCalendar_nextArrow').click()
    #     mounthyear = self.driver.find_elements(By.XPATH, self.sele_seconddate_id)
    #     for ele in mounthyear:
    #         if ele.get_attribute("title") == date:
    #             ele.click()
    #             print('given values is clicked')
    #             break



    # def dynamicdatepic1(self, mounth, date):
    #     self.driver.find_element(By.ID, self.clk_firdatetimepikerclk_id).click()  # contentbody_txtStartDate
    #     # //*[@id="contentbody_ajxCalStartDate_title"]
    #     self.selectmounth = 'contentLeftBody_ajxFromDateCalendar_title"]'  # this xpath is belongs to all mounths
    #     while True:
    #         element = self.driver.find_element(By.ID, self.selectmounth)
    #         if element.text == mounth:
    #             element.click()
    #             break
    #         else:
    #             self.driver.find_element(By.ID,
    #                                      'contentLeftBody_ajxFromDateCalendar_prevArrow').click()  # this xpath is used to click on arrow button.
    #
    #     mounthyear = self.driver.find_elements(By.ID, self.sele_firstdate_id)
    #     for ele in mounthyear:
    #         if ele.get_attribute("title") == date:
    #             ele.click()
    #             break
    #
    # def dynamicdatepicker2(self, mounth, date):
    #     self.driver.find_element(By.ID, self.clk_secdatetimepikerclk_id).click()
    #     # //*[@id="contentbody_ajxCalEndDate_title"]
    #     self.selectmounth = 'contentLeftBody_ajxToDateCalendar_title"]'  # this xpath is belongs to all mounths
    #     while True:
    #         element = self.driver.find_element(By.ID, self.selectmounth)
    #         if element.text == mounth:
    #             element.click()
    #             break
    #         else:
    #             # contentbody_ajxCalEndDate_nextArrow
    #             self.driver.find_element(By.ID, 'contentbody_ajxCalEndDate_nextArrow').click()
    #     mounthyear = self.driver.find_elements(By.ID, self.sele_seconddate_id)
    #     for ele in mounthyear:
    #         if ele.get_attribute("title") == date:
    #             ele.click()
    #             print('given values is clicked')
    #             break

    def exportcsvclk(self):

        self.driver.find_element(By.ID, self.btn_csrpts).click()
        time.sleep(3)


    def getreportclk(self):
        time.sleep(5)
        self.driver.find_element(By.XPATH, self.btn_getreprt_id).click()












