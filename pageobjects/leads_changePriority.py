import time
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class Leads_ChangePrority:

    btn_clkLeads_xpath='//*[@id="header"]/div[2]/ul/li[4]/a/span'
    btn_clkonCriminal_Manage_id='contentMainbody_rpLeads_gdDataSets_1_lbDatasetAccess_1'
    clk_ChangePriority_xpath='//*[@id="lnkChangePriority"]'
    all_campains_xpath="//ul[@id='batchsort']//div"
    clk_ChangePriority_Close_Id='btnPriorityCancel'

    def __init__(self, driver):
        self.driver = driver

    def clkLeadsbtn(self):
        self.driver.find_element(By.XPATH, self.btn_clkLeads_xpath).click()

    def clkonManage(self):
        self.driver.find_element(By.ID, self.btn_clkonCriminal_Manage_id).click()

    def clkonChangePrority(self):
        self.driver.find_element(By.XPATH, self.clk_ChangePriority_xpath).click()

    def dragandDrop(self):
        source1 = WebDriverWait(self.driver, 20).until(EC.element_to_be_clickable((By.XPATH, '//ul//*[@id="4731"]')))  # 5-testRaj
        target1 = WebDriverWait(self.driver, 20).until( EC.element_to_be_clickable((By.XPATH, '//ul//*[@id="4728"]'))) # 2-test

        # source1 = self.driver.find_element(By.XPATH, '//ul//*[@id="4731"]')  # 5-testRaj  #Working
        # target1 = self.driver.find_element(By.XPATH, '//ul//*[@id="4450"]')  # 9-priyanka #Working
        actions = ActionChains(self.driver)
        actions.drag_and_drop(source1, target1).perform()
        # actions.click_and_hold(source1).move_to_element(target1).release().perform()  #Working
        # actions.click_and_hold(source1).move_to_element(target1).pause(2).move_by_offset(20, 20).release().perform()#w
        time.sleep(2)

    def clkChagePriorityClose(self):
        self.driver.find_element(By.ID, self.clk_ChangePriority_Close_Id).click()




