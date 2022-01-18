from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
driver = webdriver.Chrome(ChromeDriverManager().install())
driver.get("http://d21.dit.dharani.org/")
driver.find_element(By.ID, 'contentMainBody_txtEmailID').send_keys('hr@dharani.co.in')
driver.find_element(By.ID, 'contentMainBody_txtPassword').send_keys('sdlkvj54hit78')
driver.find_element(By.ID, 'contentMainBody_btnSubmit').click()
time.sleep(5)
driver.get("http://d21.dit.dharani.org/addcase-MA==")
time.sleep(5)
#drp=driver.find_element(By.XPATH, '//*[@id="Table2"]/tbody/tr[2]/td[1]/div[2]/div/div/a')
#drp = driver.find_elements(By.XPATH , "//select[@class='validate[required] jqTransformHidden' and @id='ddlRelationShips']//option")
#print(drp.is_displayed())
drp = driver.find_element(By.XPATH, "//*[@id='ddlRelationShips']")
select = Select(drp)
select_options=select.options
for r in select_options:
    print(r.text)
    #if r.text=="NJ Small Claims":
        #r.click()
       # break

#for e in drp:
    #print(e.)


#time.sleep(5)
#for e in drp:
    #print(e.text)
#drp=driver.find_element(By.ID, 'contentMainbody_btnLeadsOnDemand').click()
#time.sleep(5)

'''
ele = driver.find_elements(By.XPATH, '//ul[@id="Table2"]/tbody/tr[2]/td[1]/div[2]/div/div/a/li')
print(len(ele))
for e in ele:
    print(e.text)
    if e.text=="NJ Small Claims":
        e.click()
        break
        '''

'''
ele =driver.find_element(By.ID, 'contentMainbody_ddlDatasets')
select = Select(ele)
select_options=select.options
for r in select_options:
    print(r.text)
    if r.text=="NJ Small Claims":
        r.click()
        break
        '''



'''
def test_drp(ele,value):
     ele = Select(driver.find_element(By.ID, 'contentMainbody_ddlDatasets'))
     ele.select_by_visible_text(value)
     
def test_select_value():
'''


#fi = len(ele.options)
#print(dir(fi))
#print(fi.text())
'''
time.sleep(2)
for i in ele:
    fi = len(ele.options)
    print(i.text)
    #i.click()
    '''



