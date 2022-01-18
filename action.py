from selenium import  webdriver
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome(ChromeDriverManager().install())
driver.get("http://d21.dit.dharani.org/")
driver.find_element(By.ID, 'contentMainBody_txtEmailID').send_keys('hr@dharani.co.in')
driver.find_element(By.ID, 'contentMainBody_txtPassword').send_keys('sdlkvj54hit78')
driver.find_element(By.ID, 'contentMainBody_btnSubmit').click()
time.sleep(5)
driver.get("http://d21.dit.dharani.org/leadBatchinfo-MTAx")
time.sleep(2)
driver.find_element(By.ID, 'lnkChangePriority').click()
source=driver.find_element(By.ID , '4745')
#target=driver.find_element(By.)
actions = ActionChains(driver)
actions.drag_and_drop_by_offset(source, 100, 20).perform()