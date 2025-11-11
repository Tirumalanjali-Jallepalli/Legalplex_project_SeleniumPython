import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture()     #fixtures for every testcases preconditon.
@pytest.mark.smoke
def test_setup(browser):
    if browser == 'chrome':
        driver = webdriver.Chrome(executable_path=".\\drivers\\chromedriver.exe")
        driver.maximize_window()
        print("chrome launched")
    elif browser == 'firefox':
        driver = webdriver.Firefox(executable_path=".\\drivers\\geckodriver.exe")
        driver.maximize_window()
        print("firefox launched")
    elif browser == 'ie':
        driver = webdriver.Ie(executable_path=".\\drivers\\IEDriverServer.exe")
        driver.maximize_window()
        print("internet explorer is launched")
    else:
        # driver = webdriver.Chrome(executable_path=".\\drivers\\chromedriver.exe")
        driver_service = Service(executable_path=ChromeDriverManager().install())
        driver = webdriver.Chrome(service=driver_service)
        # driver = webdriver.Chrome()
        driver.maximize_window()
    return driver


def pytest_addoption(parser):  # take values from clr or hooks
    parser.addoption("--browser")


@pytest.fixture()  # giving parser value to setup method
def browser(request):
    return request.config.getoption("--browser")


# def pytest_configure(config):
#     config._metadata['project name'] = 'Legalplex'
#     config._metadata['module name'] = 'login'
#     config._metadata['Tester'] = 'Govindh'


# @pytest.mark.optionalhook
# def pytest_metadata(metadata):
#     metadata.pop("pluging", None)
#     metadata.pop("JAVA-HOME", None)
