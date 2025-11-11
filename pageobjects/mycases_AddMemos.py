import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class Mycases_AddMemos:

    btn_homemycase_xpath="//div[@class='middleNav']//a//span[text()='My Cases']" #home button
    txt_searchname_id="contentMainbody_usSearchControl1_txtSearchText"  #search box
    drp_selelements_xpath = "//table[@class='mainForm simpletable']//ul//li//a[@href='#']"
    btn_search_id="contentMainbody_usSearchControl1_btnSubmit"
    all_elements_xpath="//table[@class='wrapText']//tbody//td//a"

    ############ Add Memos Paths ############
    clkMemosandfiles_xpath='//*[@id="caseDetailsMenu"]/li[4]/a/span'
    clknewMemo_xpath='//*[@id="contentBody_AddMemo"]/span'
    selAcesslevel_id='contentBody_ddlAccessLevel'
    txt_Memo_id='contentBody_txtMemoNote'
    clk_newMemo_save_xpath='//*[@id="contentBody_btnSaveMemo"]'
    clk_newMemo_clear_xpath='//*[@id="contentBody_btnClearMemo"]'
    clk_newMemo_close_xpath='//*[@id="contentBody_btnCancleMemo"]'

    ############ edit the added memos #############

    clkonedit_xpath='//*[@id="contentBody_gvMemos_lbtneditMemo_0"]'
    clkondel_xpath="//table[@id='contentBody_gvMemos']//a[@title='Click here to delete']"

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

    ############ Add Memos Implementation ############

    def clkonMemosFiles(self):
        window_after = self.driver.window_handles[1]  # for this code we have create Function and call whenever it's required.
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clkMemosandfiles_xpath).click()

    def clkonnewMemo(self):
        self.driver.find_element(By.XPATH, self.clknewMemo_xpath).click()

    def selAcessLevel(self, level):
        select = Select(self.driver.find_element(By.ID, self.selAcesslevel_id))  # for first Am and Pm.
        select.select_by_visible_text(level)
        time.sleep(2)

    def entTextOnMemo(self, text):
        self.driver.find_element(By.ID, self.txt_Memo_id).clear()
        self.driver.find_element(By.ID, self.txt_Memo_id).send_keys(text)

    def clkonsave(self):
        self.driver.find_element(By.XPATH, self.clk_newMemo_save_xpath).click()

    def clkonclear(self):
        self.driver.find_element(By.XPATH, self.clk_newMemo_clear_xpath).click()

    def clkonclose(self):
        self.driver.find_element(By.XPATH, self.clk_newMemo_close_xpath).click()

    def clkonedit(self):
        self.driver.find_element(By.XPATH, self.clkonedit_xpath).click()

