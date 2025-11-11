import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class ManageInvoicesTaxes:
    btn_clkonsettings_xpath = '//*[@id="header"]/div[2]/ul/li[7]/a/span'
    btn_manageInvoices_id='contentMainbody_lnkbtnManageInvoices'
    clkNew_xpath='//*[@id="contentMainbody_lnkAddItem"]/span'
    txt_Name_id='contentMainbody_ucInvoiceItemControl1_txtItemName'
    drp_selService_type_id='ddlItemServieType'
    txt_UnitCost_id='contentMainbody_ucInvoiceItemControl1_txtItemUnitCost'
    txt_Quantity_id='contentMainbody_ucInvoiceItemControl1_txtItemDefaultQuantity'
    drp_selTax1_id='ddlItemTaxName1'
    drp_selTax2_id='ddlItemTaxName2'
    txt_Description_id='contentMainbody_ucInvoiceItemControl1_txtItemDescription'
    clk_save_id='contentMainbody_btnSaveItem'
    clk_clear_id='contentMainbody_btnClearPerson'
    clk_close_id='contentMainbody_btnClose'

    ########## New Taxes ########
    #//table[@id='settingTaxTable']//input



    def __init__(self, driver):
        self.driver = driver

    def clkonSettings(self):
        self.driver.find_element(By.XPATH, self.btn_clkonsettings_xpath).click()

    def clkonManageInvoices_Taxes(self):
        self.driver.find_element(By.ID, self.btn_manageInvoices_id).click()

    def clkonNew(self):
        self.driver.find_element(By.XPATH, self.clkNew_xpath).click()

    def entName(self, name):
        self.driver.find_element(By.ID, self.txt_Name_id).clear()
        self.driver.find_element(By.ID, self.txt_Name_id).send_keys(name)

    def sel_ServiceType(self, serviceType):
        select = Select(self.driver.find_element(By.ID, self.drp_selService_type_id))
        select.select_by_visible_text(serviceType)

    def entUnitCost(self, unitCost):
        self.driver.find_element(By.ID, self.txt_UnitCost_id).clear()
        self.driver.find_element(By.ID, self.txt_UnitCost_id).send_keys(unitCost)

    def entQuantity(self, quant):
        self.driver.find_element(By.ID, self.txt_Quantity_id).clear()
        self.driver.find_element(By.ID, self.txt_Quantity_id).send_keys(quant)

    def selTax1(self, tax1):
        select = Select(self.driver.find_element(By.ID, self.drp_selTax1_id))
        select.select_by_visible_text(tax1)

    def selTax2(self, tax2):
        select = Select(self.driver.find_element(By.ID, self.drp_selTax2_id))
        select.select_by_visible_text(tax2)

    def entDescription(self, descript):
        self.driver.find_element(By.ID, self.txt_Description_id).clear()
        self.driver.find_element(By.ID, self.txt_Description_id).send_keys(descript)

    def clkonSave(self):
        self.driver.find_element(By.ID, self.clk_save_id).click()

    def clkonClear(self):
        self.driver.find_element(By.ID, self.clk_clear_id).click()

    def clkonClose(self):
        self.driver.find_element(By.ID, self.clk_close_id).click()


    clk_drp_xpath='//*[@id="contentMainbody_Div1"]/div[1]/div[3]/div/div/div/a'
    Sel_drp_xpath="//div[@class='jqTransformSelectWrapper']//ul//li//a"

    def seldropdown(self, item):
        self.driver.find_element(By.XPATH, self.clk_drp_xpath).click()
        time.sleep(2)
        all_items=self.driver.find_elements(By.XPATH, self.Sel_drp_xpath)
        time.sleep(2)
        for r in all_items:
            if r.text == item:
                r.click()
                break
    # def seldropdown(self, item):
    #     self.driver.find_element(By.XPATH, self.clk_drp_xpath).click()
    #     if item=='All':
    #         self.driver.find_element(By.XPATH,'//*[@id="contentMainbody_Div1"]/div[1]/div[3]/div/div/ul/li[1]/a').click()
    #     elif item=='Items':
    #         self.driver.find_element(By.XPATH, '//*[@id="contentMainbody_Div1"]/div[1]/div[3]/div/div/ul/li[2]/a').click()
    #     elif item=='Tasks':
    #         self.driver.find_element(By.XPATH, '//*[@id="contentMainbody_Div1"]/div[1]/div[3]/div/div/ul/li[3]/a').click()
    #     else:
    #         print('value is not found')

    clk_del_xpath="//table[@id='settingItemTable']//td//a[@class='deleteitem']"
    clk_del_linkText='deleteitem'
    clk_del_yes_id='contentMainbody_btnItemDeleteYes'
    clk_del_no_id='contentMainbody_btnItemDeleteNo'

    def clkOndel(self):
        # row=self.driver.find_elements(By.XPATH, "//table[@id='settingItemTable']//tr//td[1]")
        # dele = self.driver.find_element(By.XPATH, self.clk_del_xpath)
        # for r in row:
        #     print(r)
        #     if r.text == delName:
        #         dele.click()

        self.driver.find_element(By.XPATH,
                           "//td[contains(text(), 'newite')]//following::td//a[@class='deleteitem']").click()

    def clkDelYes(self):
        self.driver.find_element(By.ID, self.clk_del_yes_id).click()

    def clkDelNo(self):
        self.driver.find_element(By.ID, self.clk_del_no_id).click()








