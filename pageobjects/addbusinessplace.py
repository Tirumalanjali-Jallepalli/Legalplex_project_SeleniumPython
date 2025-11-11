from selenium.webdriver.common.by import By
import time
import openpyxl

class Add_business_place:
    clk_myconbtn_xpath = '//*[@id="header"]/div[2]/ul/li[3]/a/span'
    clk_nebtn_xpath = '//*[@id="contentMainbody_lnkAddMyContact"]/span'
    clk_adbusinsbtn_xpath = '//*[@id="placelnk"]'
    txt_nam_id = 'contentMainbody_txtPlaceName'
    txt_businam_id = 'contentMainbody_txtPlaceBusinessName'
    txt_hom_id = 'contentMainbody_txtPlaceHomePhone'
    txt_wor_id = 'contentMainbody_txtPlaceWorkPhone'
    txt_mobnumbe_id = 'contentMainbody_txtPlaceMobilePhone'
    txt_plac_id = 'contentMainbody_txtPlaceTitle'
    txt_adres_id = 'contentMainbody_txtPlaceAddressLine1'
    txt_cit_id = 'contentMainbody_txtPlaceCity'
    txt_sta_id = 'contentMainbody_txtPlaceState'
    txt_zi_id = 'contentMainbody_txtPlaceZip'
    txt_count_id = 'contentMainbody_txtplaceCountry'
    txt_mem_id = 'contentMainbody_txtPlaceMemo'
    clk_sav_id = 'contentMainbody_btnPlaceSave'
    clk_cle_id = 'contentMainbody_btnPlaceClear'
    clk_canel_id = 'contentMainbody_btnPlaceCancel'

    def __init__(self, driver):
        self.driver = driver

    def clkoncontactsbtn(self):
        self.driver.find_element(By.XPATH, self.clk_myconbtn_xpath).click()

    def clkonnewbtn(self):
        self.driver.find_element(By.XPATH, self.clk_nebtn_xpath).click()

    def clkonaddbusinessbtn(self):
        self.driver.find_element(By.XPATH, self.clk_adbusinsbtn_xpath).click()

    def txtnames(self, nam):
        self.driver.find_element(By.ID, self.txt_nam_id).send_keys(nam)

    def txtbusinesname(self, businesname):
        self.driver.find_element(By.ID, self.txt_businam_id).send_keys(businesname)

    def txthome(self, home):
        self.driver.find_element(By.ID, self.txt_hom_id).send_keys(home)

    def txtwork(self, work):
        self.driver.find_element(By.ID, self.txt_wor_id).send_keys(work)

    def txtmobilenum(self, mobile):
        self.driver.find_element(By.ID, self.txt_mobnumbe_id).send_keys(mobile)

    def txtplace(self, titlework):
        self.driver.find_element(By.ID, self.txt_plac_id).send_keys(titlework)

    def txtaddress(self, address):
        self.driver.find_element(By.ID, self.txt_adres_id).send_keys(address)

    def txtcity(self, city):
        self.driver.find_element(By.ID, self.txt_cit_id).send_keys(city)

    def txtstate(self, state):
        self.driver.find_element(By.ID, self.txt_sta_id).send_keys(state)

    def txtzip(self, zip):
        self.driver.find_element(By.ID, self.txt_zi_id).send_keys(zip)

    def txtcountry(self, country):
        self.driver.find_element(By.ID, self.txt_count_id).send_keys(country)

    def txtmemo(self, memo):
        self.driver.find_element(By.ID, self.txt_mem_id).send_keys(memo)

    def clksave(self):
        self.driver.find_element(By.ID, self.clk_sav_id).click()

    def clkclear(self):
        self.driver.find_element(By.ID, self.clk_cle_id).click()

    def clkcancel(self):
        self.driver.find_element(By.ID, self.clk_canel_id).click()








