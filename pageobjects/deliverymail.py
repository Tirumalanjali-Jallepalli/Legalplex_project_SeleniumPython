import string

from selenium import webdriver
from selenium.webdriver.common.by import By
import random


class Deliverymail():
    btn_lead_xpath='//*[@id="header"]/div[2]/ul/li[4]/a/span'
    btn_deliveremai_id="contentMainbody_linkDeliveryEmail"
    txt_mailchange_id="contentMainbody_txtDeliveryEmail"
    btn_updte_mai_id="contentMainbody_btnUpdateDeliveryEmail"

    def __init__(self, driver):
        self.driver = driver

    def leabt(self):
        self.driver.find_element(By.XPATH,self.btn_lead_xpath).click()
    def deliverymai(self):
        self.driver.find_element(By.ID, self.btn_deliveremai_id).click()
    def mailchage(self,mail):
        self.driver.find_element(By.ID, self.txt_mailchange_id).clear()
        self.driver.find_element(By.ID, self.txt_mailchange_id).send_keys(mail)


    def clkonupdte(self):
        self.driver.find_element(By.ID, self.btn_updte_mai_id).click()









