from selenium.webdriver.common.by import By


class Loginpage:
    text_email_id = "contentMainBody_txtEmailID"
    text_password_id = "contentMainBody_txtPassword"
    btn_login_id = "contentMainBody_btnSubmit"
    btn_logout_xpath = "//*[@id='topNav']/div/div/div[2]/ul/li[2]/a/span"

    def __init__(self, driver):
        self.driver = driver

    def setusername(self, username):
        self.driver.find_element(By.ID, self.text_email_id).clear()
        self.driver.find_element(By.ID, self.text_email_id).send_keys(username)

    def setpassword(self, password):
        self.driver.find_element(By.ID, self.text_password_id).clear()
        self.driver.find_element(By.ID, self.text_password_id).send_keys(password)

    def loginclick(self):
        self.driver.find_element(By.ID, self.btn_login_id).click()

    def logoutclick(self):
        self.driver.find_element(By.XPATH, self.btn_logout_xpath).click()
