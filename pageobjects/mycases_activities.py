import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class Activities:

    btn_homemycase_xpath="//div[@class='middleNav']//a//span[text()='My Cases']" #home button
    txt_searchname_id="contentMainbody_usSearchControl1_txtSearchText"  #search box
    drp_selelements_xpath = "//table[@class='mainForm simpletable']//ul//li//a[@href='#']"
    btn_search_id="contentMainbody_usSearchControl1_btnSubmit"
    all_elements_xpath="//table[@class='wrapText']//tbody//td//a"  #all elements related to your search

    ########## Activities Paths ##########
    clk_activities_xpath = '//*[@id="caseDetailsMenu"]/li[7]/a/span'
    sel_drp1_id='contentBody_ddlDate'
    sel_drp2_id='contentBody_ddlAction'
    clkOnSearch_id='contentBody_btnGetActivities'

    ########## Print ############
    clkonPrint_id='ucCaseInformationControl1_lnkBtnPrint'
    clkdownload_xpath='//*[@id="icon"]/iron-icon'
    ########## Send Fax ############
    clkonSendFax_id='ucCaseInformationControl1_lnkBtnSendFax'
    txt_recpt_name_id='ucCaseInformationControl1_txtFaxUser'
    txt_recpt_number_id='ucCaseInformationControl1_txtFaxUserNumber'
    clkonAddRecpient_xpath='//*[@id="ucCaseInformationControl1_lnkbtnAddRecp"]/span/span'
    txt_coverLetter_id='ucCaseInformationControl1_txtPlaceMemo'
    clkFaxsend_id='ucCaseInformationControl1_btnSaveFax'
    clkFaxclear_id='ucCaseInformationControl1_btnClearFax'
    clkFaxcancel_id='ucCaseInformationControl1_btnCancleFax'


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

    def clkonactivities_btn(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clk_activities_xpath).click()

    def sel_drp1(self, drp1):
        select = Select(self.driver.find_element(By.ID, self.sel_drp1_id))
        select.select_by_visible_text(drp1)
        time.sleep(2)

    def sel_drp2(self, drp2):
        select = Select(self.driver.find_element(By.ID, self.sel_drp2_id))
        select.select_by_visible_text(drp2)
        time.sleep(2)

    def clkActivitySearch_btn(self):
        self.driver.find_element(By.ID, self.clkOnSearch_id).click()

    def clkonPrint(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.ID, self.clkonPrint_id).click()

    # def clkondownload(self):
    #     window_after = self.driver.window_handles[2]
    #     self.driver.switch_to.window(window_after)
    #     time.sleep(2)
    #     self.driver.find_element(By.XPATH, self.clkdownload_xpath).click()

    def clkonSendFax(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.ID, self.clkFaxsend_id).click()





