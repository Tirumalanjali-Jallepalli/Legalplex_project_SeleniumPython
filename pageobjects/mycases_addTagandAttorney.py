import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class AddTagandAttorney:

    btn_homemycase_xpath="//div[@class='middleNav']//a//span[text()='My Cases']" #home button
    txt_searchname_id="contentMainbody_usSearchControl1_txtSearchText"  #search box
    drp_selelements_xpath = "//table[@class='mainForm simpletable']//ul//li//a[@href='#']"
    btn_search_id="contentMainbody_usSearchControl1_btnSubmit"
    all_elements_xpath="//table[@class='wrapText']//tbody//td//a"  #all elements related to your search

    ######### Add Tag Paths ##########
    clkonAddTag_id='ucCaseInformationControl1_lnkaddCaseTagList'
    drp_AllcaseTags_xpath="//ul[@role='listbox']//li//a"
    clkoncasetag_id='ucCaseInformationControl1_txtCaseTags'
    clkonNewAddTag_xpath='//*[@id="ucCaseInformationControl1_lnkaddCaseTag"]/span/span'
    clkonTagclose_id='ucCaseInformationControl1_btnSaveCancleTag'
    clkdelTag_xpath="//div[@id='caseTagList']//div//a"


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

    def clkonAddTag(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.ID, self.clkonAddTag_id).click()

    def selCaseTag(self, casetag):
        self.driver.find_element(By.ID, self.clkoncasetag_id).send_keys(casetag)
        # time.sleep(2)
        # tags = self.driver.find_elements(By.XPATH, self.drp_AllcaseTags_xpath)
        # time.sleep(2)
        # # print(elements)
        # for ele in tags:
        #     if ele.text == casetag:
        #         ele.click()
        #         break

    def clkOnNewAddTag(self):
        self.driver.find_element(By.XPATH, self.clkonNewAddTag_xpath).click()

    def ClkOnTagClose(self):
        self.driver.find_element(By.ID, self.clkonTagclose_id).click()

    ########### DELETE TAG #########
    def clkDeleteTag(self):
        self.driver.find_element(By.XPATH, self.clkdelTag_xpath).click()
        # all=self.driver.find_element(By.XPATH, self.clkdelTag_xpath)
        # for ele in all:
        #     if ele.text==tag:
        #         all.click()
        #         break

        ######### Add Attorney Paths ##########

    clkonAddAttorney_id = 'ucCaseInformationControl1_lnkaddAttorney'
    sel_Attorney_id = 'ucCaseInformationControl1_ddlAttornies'
    clkAssign_id = 'ucCaseInformationControl1_btnAssignAttorney'
    clkAttorneyClose_id = 'ucCaseInformationControl1_btnCancleAttorney'
    clkAttornydel_xpath="//table[@id='ucCaseInformationControl1_dlAtternies']//div//a"
    clkAttorndelYes_id='ucCaseInformationControl1_dlAtternies_btnDeleteAttorneyYes_0'
    clkAttorndelNo_id='ucCaseInformationControl1_dlAtternies_btnDeleteAttorneyNo_0'

    def clkonAddAttorney(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.ID, self.clkonAddAttorney_id).click()

    def sel_Attorney(self, attorn):
        select = Select(self.driver.find_element(By.ID, self.sel_Attorney_id))
        # select.select_by_visible_text(attorn)
        # time.sleep(2)
        if select == attorn:
            select.select_by_visible_text(attorn)
            time.sleep(2)
        else:
            self.driver.find_element(By.ID, self.clkAttorneyClose_id)


    def clkonAssign(self):
        self.driver.find_element(By.ID, self.clkAssign_id).click()

    def clkonAttornClose(self):
        self.driver.find_element(By.ID, self.clkAttorneyClose_id)

    def clkonAttornDel(self):
        self.driver.find_element(By.XPATH, self.clkAttornydel_xpath).click()

    def clkDelAttorn(self):
        self.driver.find_element(By.XPATH, self.clkAttornydel_xpath).click()

    def clkAttornDelYes(self):
        self.driver.find_element(By.ID, self.clkAttorndelYes_id).click()

    def clkAttornDelNo(self):
        self.driver.find_element(By.ID, self.clkAttorndelYes_id).click()