import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.select import Select


class Mycases:

    btn_homemycase_xpath="//div[@class='middleNav']//a//span[text()='My Cases']" #home button
    txt_searchname_id="contentMainbody_usSearchControl1_txtSearchText"  #search box
    #need to click on dropdown which you want bcz when you click on dropdown only elements in it will show
   # drp_selelements_xpath="//select[@id='contentMainbody_usSearchControl1_ddlSearchType']//option"  #dropdown elements #original path
    #//table[@class='mainForm simpletable']//select[@id='contentMainbody_usSearchControl1_ddlSearchType']//option
    drp_selelements_xpath = "//table[@class='mainForm simpletable']//ul//li//a[@href='#']"
    btn_search_id="contentMainbody_usSearchControl1_btnSubmit"
    all_elements_xpath="//table[@class='wrapText']//tbody//td//a"  #all elements related to your search


    ####This page objects related to the Mycases_Events#########################


    btn_eventsbtn_css="div[class='casemiddleNav'] ul li[class='iEvent'] a span"  #clk on event btn in next window (window of one)
    btn_newbtn_xpath="//div[@class='optionsAddNew']//a//span//span"  #clk on new btn
    txt_title_id="contentBody_txtEventTitle"
    picker1_sel_date_xpath='//*[@id="contentBody_txtDate"]'
    picker2_sel_date_xpath='//*[@id="contentBody_txtEndDate"]'
    drp1_day_id="contentBody_ddlEventMeridiem"
    drp2_day_id='contentBody_ddlEventMeridian'
    check_firm_cal_id='contentBody_chkDisplayInFirmCalender'
    check_my_cal_id='contentBody_chkDisplayInMyCalender'
    txt_Memo_id="ctl00$contentBody$txtEventMemo"
    btn_clear_id="contentBody_btnClearEvent"  #to clear the entered data.
    btn_cancel_id="contentBody_btnCancleEvent"  #to cancel the events pop-up
    btn_save_id="contentBody_btnSaveEvent"
    clkevents = '//*[@id="header"]/div[2]/ul/li[6]/a/span'
    clkdropdown = '//*[@id="container"]/div[2]/div/div/a'
    clkfirm = '//*[@id="container"]/div[2]/div/ul/li[1]/a'


    #####################This page objects elements belongs to the Mycases_Charges################

    btn_chrgebtn_xpath="//div[@class='casemiddleNav']//ul//li[@class='iCharge']//span"  #to click on charges.
    btn_newtbncharge_xpath="//div[@class='optionsAddNew']//span[@class='addnew']//span"  #to click on new button.
    txt_chargenum_id="contentBody_txtchargeViolationNumber" #to enter charge number
    txt_chargecode_id="contentBody_txtchargeViolationCode"  #to enter charge code
    picker_date_id="contentBody_txtDate" #to click on date time picker.
    picker_dateelements_xpath="//table[@id='contentBody_ajxChargesCalendar_daysTable']//tbody//td//div" #to select any one date
    txt_enttime_xpath="//div[@class='ajxCalendar']//input[@name='ctl00$contentBody$txtHour']" #to enter time in it. #//div[@class='ajxCalendar']//input[@name='ctl00$contentBody$txtHour']
    drp_charge_day_id="contentBody_ddlMeridiem"  # to select Am or Pm while entering to the charge case details.
    txt_fine_id="contentBody_txtchargeViolationFine" #to enter fine in the text box.
    txt_discription_id="contentBody_txtchargeViolationDescription"  # to enter any discription about case
    txt_memo_id="contentBody_txtchargeMemo" #to enter memo
    btn_charge_save_id="contentBody_btnSaveCharges" #to save charge related information.
    btn_charge_clear_id="contentBody_btnClearCharge" #to clear charge related information.
    btn_charge_cancel_id="contentBody_btnCancleCharge" #to cancel charge related information.


    ###########################This Page Objects Belongs to The Files&Memos######################

    btn_memosNfiles_xpath = '//*[@id="caseDetailsMenu"]/li[4]/a/span'
    btn_addnew_xpath='//*[@id="contentBody_lnkAddFiles"]/span/span'
    txt_filetitle_id="contentBody_txtFileTitle"
    drp_fileaccesslevel_id="contentBody_ddlFileAccessLevel"
    uploader_Fileupload_id="contentBody_fupselectFile"
    btn_filesave_id="contentBody_btnSaveFiles"      #to save file related details in memos&files
    btn_fileclear_id="contentBody_btnClearFiles"      #to clear file related details in memos&files
    btn_filecancel_id="contentBody_btnCancleFiles"    #to cancel file related details in memos&files


    ####################################END OF The Files&Memos#########################################################

                ##############   Events   ###############
    def __init__(self,driver):
        self.driver = driver

    def clkonhomemycase(self):
        self.driver.find_element(By.XPATH, self.btn_homemycase_xpath).click()

    def entnamonsearch(self,name):
        self.driver.find_element(By.ID, self.txt_searchname_id).send_keys(name)

    def seledataset(self, datasetname):
        self.driver.find_element(By.XPATH,
                            '//*[@id="contentMainbody_usSearchControl1_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/div/a').click()
        time.sleep(2)
        elements = self.driver.find_elements(By.XPATH, self.drp_selelements_xpath)
        time.sleep(2)
        #print(elements)
        for ele in elements:
            if ele.text == datasetname:
                ele.click()
                break

    def clkonsearchbtn(self):
        self.driver.find_element(By.ID, self.btn_search_id).click()


    def clkonseacredname(self,name):
        all_names=self.driver.find_elements(By.XPATH, self.all_elements_xpath)
        for names in all_names:
            if names.text == name+" ":
                names.click()
                break


    def clkoneventsbtn(self):
        window_after = self.driver.window_handles[1]     ####for this code we have create Function and call whenever it's required.
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.CSS_SELECTOR, self.btn_eventsbtn_css).click()

    def clkonnewbtn(self):
        self.driver.find_element(By.XPATH, self.btn_newbtn_xpath).click()

    def entTitle(self, titlename):
        self.driver.find_element(By.ID, self.txt_title_id).send_keys(titlename)

    def selStartdate(self, start_date):
        self.driver.find_element(By.XPATH, self.picker1_sel_date_xpath).clear()
        self.driver.find_element(By.XPATH, self.picker1_sel_date_xpath).send_keys(start_date)


    def sel_Startdaytime(self, Start_daytime):
        select = Select(self.driver.find_element(By.ID, self.drp1_day_id))  # for first Am and Pm.
        select.select_by_visible_text(Start_daytime)
        time.sleep(2)

    def selEnddate(self,  end_date):
        self.driver.find_element(By.XPATH, self.picker2_sel_date_xpath).clear()
        self.driver.find_element(By.XPATH, self.picker2_sel_date_xpath).send_keys(end_date)

        # self.selectmonth = '//*[@id="contentBody_ajxCalendarEndDate_title"]'  # this xpath is belongs to all mounths
        # while True:
        #     element = self.driver.find_element(By.XPATH, self.selectmonth)
        #     if element.text == month:
        #         element.click()
        #         break
        #     else:
        #         self.driver.find_element(By.XPATH, '//*[@id="contentBody_ajxCalendarEndDate_nextArrow"]').click()
        #
        # all_dates = self.driver.find_elements(By.XPATH, '//tbody[@id="contentBody_ajxCalendarEndDate_daysBody"]//tr//td')
        # for date in all_dates:
        #     if date.get_attribute("title") == end_date:
        #         date.click()
        #         break



    def sel_Enddaytime(self, End_daytime):
        select = Select(self.driver.find_element(By.ID, self.drp2_day_id))  # for first Am and Pm.
        select.select_by_visible_text(End_daytime)
        time.sleep(2)

    def checkFirmCal(self):
        # self.driver.find_element(By.ID, self.check_firm_cal_id).clear()
        self.driver.find_element(By.ID, self.check_firm_cal_id).click()

    def checkMyCal(self):
        # self.driver.find_element(By.ID, self.check_my_cal_id).clear()
        self.driver.find_element(By.ID, self.check_my_cal_id).click()


    def entMemo(self,message):  #enter on textarea textbox.
        self.driver.find_element(By.NAME, self.txt_Memo_id).clear()
        self.driver.find_element(By.NAME, self.txt_Memo_id).send_keys(message)


    def clkonclear(self):  # to clear entered details
        self.driver.find_element(By.ID, self.btn_clear_id).click()

    def clkoncancel(self):  #to cancel the add_event_popup
        self.driver.find_element(By.ID, self.btn_cancel_id).click()


    def clkonsave(self):  #to save the entered data
        self.driver.find_element(By.ID, self. btn_save_id).click()


    Events_btn_homePage_xpath='//*[@id="header"]/div[2]/ul/li[6]/a/span'
    drp_Bothcalender_xpath="//div[@class='jqTransformSelectWrapper']//ul//li//a"

    def ClkEventsBtnOnHomePage(self):
        window_after = self.driver.window_handles[0]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.Events_btn_homePage_xpath).click()

    def selCalender(self, cal):
        self.driver.find_element(By.XPATH, '//*[@id="container"]/div[2]/div/div/a').click()
        if cal == 'Firm Calendar':
            self.driver.find_element(By.XPATH, '//*[@id="container"]/div[2]/div/ul/li[1]/a').click()  #Calender click
        elif cal == 'My Calendar':
            self.driver.find_element(By.XPATH, '//*[@id="container"]/div[2]/div/ul/li[2]/a').click()
        else:
            print('Calender Name Not Found')

    def FirmCalender(self, FirmCal):

        self.selectmonth = '//*[@id="calendar"]/div[1]/div/div[2]/span/h5'  # this xpath is belongs to all mounths
        while True:
            element = self.driver.find_element(By.XPATH, self.selectmonth)
            if element.text == FirmCal:
                # element.click()
                break
            else:
                self.driver.find_element(By.XPATH, '//*[@id="calendar"]/div[1]/div/div[1]/span[2]/span/span').click()

    def MyCalender(self, MyCal):

        self.selectmonth = '//*[@id="MyCalendar"]/div[1]/div/div[2]/span/h5'  # this xpath is belongs to all mounths
        while True:
            ele = self.driver.find_element(By.XPATH, self.selectmonth)
            if ele.text == MyCal:
                # element.click()
                break
            # elif ele < MyCal:
            #     self.driver.find_element(By.XPATH, '//*[@id="calendar"]/div[1]/div/div[1]/span[1]/span/span').click()
            else:
                self.driver.find_element(By.XPATH, '//*[@id="MyCalendar"]/div[1]/div/div[1]/span[2]/span/span').click() ##NextArrow

    # def StaticEvent(self):
    #     self.driver.find_element(By.XPATH, '//*[@id="calendar"]/div[2]/div/div/div[1]/div/span').click()
    #     time.sleep(2)
    #     self.driver.find_element(By.XPATH, '/html/body/div[1]/div[11]/div/button').click()

    ######################## Below functions are related to the Mycases_charges#########################

    def clkoncharge(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.btn_chrgebtn_xpath).click()

    def clkonchargenew(self):
        self.driver.find_element(By.XPATH, self.btn_newtbncharge_xpath).click()

    def entchargenum(self, chargenum):
        self.driver.find_element(By.ID, self.txt_chargenum_id).send_keys(chargenum)

    def entchargcode(self, chargecode):
        self.driver.find_element(By.ID, self.txt_chargecode_id).send_keys(chargecode)
    def selchargedate(self,dates):
        self.driver.find_element(By.ID, self.picker_date_id).click()
        all_dates=self.driver.find_elements(By.XPATH, self.picker_dateelements_xpath)
        for date in all_dates:
            if date.get_attribute("title") == dates:
                date.click()
                time.sleep(2)
                break

    def entchargetime(self, time):
        self.driver.find_element(By.XPATH, self.txt_enttime_xpath).clear()
        self.driver.find_element(By.XPATH, self.txt_enttime_xpath).send_keys(time)

    def selchargeday(self):
        select = Select(self.driver.find_element(By.ID, self.drp_charge_day_id))  # for first Am and Pm.
        select.select_by_index('0')
        time.sleep(2)

    def entchargefine(self, fine):
        self.driver.find_element(By.ID, self.txt_fine_id).send_keys(fine)

    def entchargedisc(self,discription):
        self.driver.find_element(By.ID, self.txt_discription_id).send_keys(discription)

    def entchargememo(self, memo):
        self.driver.find_element(By.ID, self.txt_memo_id).send_keys(memo)

    def clkonchargeclear(self):  # to click on clear
        self.driver.find_element(By.ID, self.btn_charge_clear_id).click()

    def clkonchargecancel(self):  #to click on cancel
        self.driver.find_element(By.ID, self.btn_charge_cancel_id).click()

    def clkonchargesave(self): #to click on save to charge details
        self.driver.find_element(By.ID, self.btn_charge_save_id).click()

    ########################################End of charges#######################################################
    #
    # btn_memosNfiles_xpath = '//*[@id="caseDetailsMenu"]/li[4]/a/span'
    # btn_addnew_xpath = '//*[@id="contentBody_lnkAddFiles"]/span/span'
    # txt_filetitle_id = "contentBody_txtFileTitle"
    # drp_fileaccesslevel_id = "contentBody_ddlFileAccessLevel"
    # uploader_Fileupload_id = "contentBody_fupselectFile"
    def clkonmemosNfiles(self): #to click on memos&files button.
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.btn_memosNfiles_xpath).click()

    def clkonfilenewbtn(self):  # to click on + button related to files
        self.driver.find_element(By.XPATH, self.btn_addnew_xpath).click()

    def entfiletitle(self,title):  #to enter title textbox related to files
        self.driver.find_element(By.ID, self.txt_filetitle_id).send_keys(title)

    def selaccesslevel(self, value):  #to select access level in dropdown
        s = Select(self.driver.find_element(By.ID,self.drp_fileaccesslevel_id))
        s.select_by_index(value)

    def uploadfile(self, file):
        self.driver.find_element(By.ID, self.uploader_Fileupload_id).send_keys(file)


    def filesave(self):
        self.driver.find_element(By.ID,self.btn_filesave_id).click()

    def fileclear(self):
        self.driver.find_element(By.ID, self.btn_fileclear_id).click()

    def filecancel(self):
        self.driver.find_element(By.ID, self.btn_filecancel_id).click()



    ############################end of files related data###########################################

