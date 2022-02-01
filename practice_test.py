from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select

# driver = webdriver.Ie(executable_path=".\\drivers\\IEDriverServer.exe")
driver = webdriver.Chrome(ChromeDriverManager().install())
driver.get("http://d21.dit.dharani.org/")
# mounth="May"
# year="2022"
# day="10"
# print(type(mounth))
# print(type(year))
# print(type(day))
driver.maximize_window()
driver.find_element(By.ID, 'contentMainBody_txtEmailID').send_keys('hr@dharani.co.in')
driver.find_element(By.ID, 'contentMainBody_txtPassword').send_keys('sdlkvj54hit78')
driver.find_element(By.ID, 'contentMainBody_btnSubmit').click()

# driver.implicitly_wait(10)
# time.sleep(2)
# driver.find_element(By.XPATH, "//div[@class='middleNav']//ul//li//span[text()='Search']").click()
# driver.find_element(By.ID, "contentMainbody_usSearchControl11_txtSearchText").clear()
# driver.find_element(By.ID, "contentMainbody_usSearchControl11_txtSearchText").send_keys('edward')
# driver.find_element(By.XPATH,
#                     '//*[@id="contentMainbody_usSearchControl11_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/div/a').click()
# time.sleep(2)
# actions = ActionChains(driver)
# actions.click(on_element=driver.find_element(By.XPATH,
#                                              '//*[@id="contentMainbody_usSearchControl11_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/ul/li[4]/a')).perform()
#
# # driver.find_element(By.XPATH,"//table[@class='mainForm simpletable']//tbody//ul//li//a[@href='#']").send_keys('NJ Traffic')
# time.sleep(2)
# driver.find_element(By.ID, 'contentMainbody_usSearchControl11_btnSubmit').click()
#elements = driver.find_elements(By.XPATH, "//table[@id='contentMainbody_gvSearch']//tbody//td//a[@href]")
# elements=driver.find_elements(By.TAG_NAME, 'a')
# print(len(elements))
# time.sleep(2)
# for ele in elements:
#     print(ele.text)
#     if ele.text=='EDWARD GARCIA':
#         ele.click()
#         print('printed the if condition')
#         break
    # if ele.text=='EDWARD GARCIA':
    #     print('i entered to if condition')
    #     ele.click()

    # if ele.text == 'C':
    #     ele.click()
    #     time.sleep(10)
    #     break

    # print(ele.text)
    # if ele.text=='EDWARD GARCIA':
    #     ele.click()
    #     break
# else:
#     print('given name is not found')

# time.sleep(2)

# to click on search button  //*[@id="ucMainMenuControl_lnkbtnSearch"]/span
# search_searchbox_id="contentMainbody_usSearchControl11_txtSearchText"
#     mdropdown_dataset_xpath='//*[@id="contentMainbody_usSearchControl11_dvSearch"]/div[2]/table[1]/tbody/tr/td[2]/div/div/a'
#     sdropdown_dataset_xpath="//table[@class='mainForm simpletable']//tbody//ul//li//a[@href='#']"
#     clkon_search_btn_id='contentMainbody_usSearchControl11_btnSubmit'
# for year xpath :-//*[@id="contentbody_ajxCalStartDate_title"]
# for mounth xpath :-//table//tbody[@id='contentbody_ajxCalStartDate_monthsBody']//td
# driver.find_element(By.XPATH, "//a[@href='leadslist']//span").click()
# time.sleep(2)
# driver.find_element(By.ID,"contentMainbody_btnVacationScheduler").click()
# time.sleep(2)
# driver.find_element(By.ID,"contentbody_txtStartDate").click()
# time.sleep(2)


# this is belongs to the datetimepicker logic if any doubts please look into below.
# mounthyear=driver.find_elements(By.XPATH, "//div[@id='contentbody_ajxCalStartDate_days']//tbody//td//div")
# mounth along with year xpath ==> //div[@id='contentbody_ajxCalStartDate_months']//tbody//td//div
# mounth="August, 2022"
# mounthyear = driver.find_elements(By.XPATH, "//div[@id='contentbody_ajxCalStartDate_days']//tbody//td//div")
# belongs to mounth
# while True:
#     elements = driver.find_element(By.XPATH, '//*[@id="contentbody_ajxCalStartDate_title"]')
#     if elements.text==mounth:
#         elements.click()
#         time.sleep(5)
#         break
#     else:
#         driver.find_element(By.ID, 'contentbody_ajxCalStartDate_nextArrow').click()
# print('while loop is closed')
# # print('here we have to start new loop that is belongs to the dates.')
# mounthyear=driver.find_elements(By.XPATH, "//div[@id='contentbody_ajxCalStartDate_days']//tbody//td//div")
# for ele in mounthyear:
#     if ele.get_attribute("title") == "Tuesday, August 23, 2022":
#         ele.click()
#         time.sleep(5)
#         print('given values is clicked')
#         break
# print('this is printing')


# driver.find_element(By.ID, 'contentbody_ajxCalStartDate_nextArrow').click()
# #time.sleep(3)
# elements=driver.find_elements(By.XPATH, "//table[@id='contentbody_ajxCalStartDate_daysTable']//tbody//td")
# for ele in elements:
#     time.sleep(1)
#     print(ele.text)
#     if ele.text=="26":
#         ele.click()
#         time.sleep(5)
# driver.close()


# driver.find_element(By.XPATH, "//a[@href='mycontacts']//span").click()
# time.sleep(2)
# driver.find_element(By.XPATH, '//*[@id="contentMainbody_lnkAddMyContact"]/span').click()
# time.sleep(2)
# driver.find_element(By.ID, "personlnk").click()
# time.sleep(2)


# driver.find_element(By.XPATH, '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[1]/div/a').click() #mounth
# driver.find_element(By.XPATH, '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[2]/div/a').click()  #day
# driver.find_element(By.XPATH, '//*[@id="pnlMyContactsAdd-info"]/div/table/tbody/tr[2]/td[2]/div[3]/div/a').click()
# time.sleep(2)
# all_mounths = driver.find_elements(By.XPATH, "//table[@class='cd_table']//tbody//ul//li//a[@href='#']")
# for mounth in all_mounths:
#     print(mounth.text)
#     if mounth.text == '1997':
#         mounth.click()
#         time.sleep(5)
#         break

# def clkonday(self,'12'):
#         all_days=self.driver.find_elements(By.XPATH, self.drp_sele_day_xpath)
#         for day in all_days:
#             if day.text==12:
#                 day.click()
#                 break

# def clkonyear(self,yearvalue):
#     all_year=self.driver.find_elements(By.XPATH, self.drp_sele_year_xpath)
#     for year in all_year:
#         if year.text==yearvalue:
#             year.click()
#             break

# driver.find_element(By.XPATH, "//a[@href='leadslist']//span").click()
# time.sleep(2)
# driver.find_element(By.ID,"contentMainbody_btnVacationScheduler").click()
# time.sleep(2)
# driver.find_element(By.ID,"contentbody_txtStartDate").click()
# elements=driver.find_elements(By.XPATH, "//table[@id='contentbody_ajxCalStartDate_daysTable']//td")
# time.sleep(2)
# for ele in elements:
#     print(ele.get_attribute('title'))
#     print(ele.text)


# print('for loop is not executed')

# to select dates belongs to same mounths  //table//tbody[@id='contentbody_ajxCalStartDate_daysBody']//td[@class!='ajax__calendar_other']
# time.sleep(5)
# driver.get("http://d21.dit.dharani.org/addcase-MA==")
# time.sleep(5)
# drp=driver.find_element(By.XPATH, '//*[@id="Table2"]/tbody/tr[2]/td[1]/div[2]/div/div/a')
# drp = driver.find_elements(By.XPATH , "//select[@class='validate[required] jqTransformHidden' and @id='ddlRelationShips']//option")
# print(drp.is_displayed())
# drp = driver.find_element(By.XPATH, "//*[@id='ddlRelationShips']")
# select = Select(drp)
# select_options=select.options
# for r in select_options:
#     print(r.text)
# if r.text=="NJ Small Claims":
# r.click()
# break

# for e in drp:
# print(e.)


# time.sleep(5)
# for e in drp:
# print(e.text)
# drp=driver.find_element(By.ID, 'contentMainbody_btnLeadsOnDemand').click()
# time.sleep(5)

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

# fi = len(ele.options)
# print(dir(fi))
# print(fi.text())
'''
time.sleep(2)
for i in ele:
    fi = len(ele.options)
    print(i.text)
    #i.click()
    '''
