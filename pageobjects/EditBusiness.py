from selenium.webdriver.common.by import By
import time

class Editbusiness:
    clkmycon_x = '//*[@id="header"]/div[2]/ul/li[3]/a/span'
    enternam_i = 'contentMainbody_txtSearchText'
    clkdropdow_x = '//*[@id="MyContacts-info"]/div[1]/div[1]/div[2]/div[2]/div/div/a'
    clkalltim_x = '//*[@id="MyContacts-info"]/div[1]/div[1]/div[2]/div[2]/div/ul/li[6]/a'
    clkonsear_i = 'contentMainbody_btnSubmit'
    clkonnam_i = "//div[@id='contactList']//tbody//span//a//h1"
    clkonedi_x = '//*[@id="btnPlaceEdit"]'
    clkonmobile_i ='txtPlaceMobilePhone'
    clkoncoun_i = 'txtPlaceCounty'
    clkonmeo_i = 'txtPlaceMemo'
    clkonsve_i = 'btnSavePlaces'
    clkoncle_i = 'btnClearPlace'
    clkoncls_i = 'btnCanclePlace'

    def __init__(self, driver):
        self.driver = driver


    def clkmyconts(self):

        self.driver.find_element(By.XPATH, self.clkmycon_x).click()

    def entername(self, name):
        self.driver.find_element(By.ID, self.enternam_i).send_keys(name)

    def clkdropdown(self):
        self.driver.find_element(By.XPATH, self.clkdropdow_x).click()

    def clickalltime(self):
        self.driver.find_element(By.XPATH, self.clkalltim_x).click()

    def clickonsearchbtn(self):
        self.driver.find_element(By.ID, self.clkonsear_i).click()

    # def clkonnames(self):
    #     self.driver.find_element(By.ID, self.clkonnam_i).click()

    def clkonnames(self, names):
        all_name = self.driver.find_elements(By.XPATH, self.clkonnam_i)
        for slecname in all_name:
            if slecname.text == names:
                slecname.click()
                break

    def clkonedit(self):
        window_after = self.driver.window_handles[1]
        self.driver.switch_to.window(window_after)
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.clkonedi_x).click()

    def clkonmobile(self, number):
        self.driver.find_element(By.ID, self.clkonmobile_i).send_keys(number)

    def clkoncountry(self, count):
        self.driver.find_element(By.ID, self.clkoncoun_i).send_keys(count)

    def clkonmemo(self, mem):
        self.driver.find_element(By.ID, self.clkonmeo_i).send_keys(mem)

    def clkonsave(self):
        self.driver.find_element(By.ID, self.clkonsve_i).click()

    def clkonclear(self):
        self.driver.find_element(By.ID, self.clkoncle_i).click()

    def clkonclose(self):
        self.driver.find_element(By.ID, self.clkoncls_i).click()
