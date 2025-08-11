import pytest
from selenium import webdriver

@pytest.fixture()
def browser(request):
    # This fixture retrieves the browser type from the command line option and returns it.
    return request.config.getoption("--browser", default="chrome")
@pytest.fixture
def setup():
    browser = 'Chrome'  # Default browser
    global driver
    if browser == 'Chrome':
        # You can add more browser options here if needed
        driver = webdriver.Chrome()
        driver.implicitly_wait(5)  # Set an implicit wait
        #driver.delete_all_cookies()
        print("<<<<<<<<<<<<< Launching Chrome browser >>>>>>>>>>>>>")
        yield driver
        #print(':::::::::::::::Tearing down the browser::::::::::::::')
        # Teardown
        driver.quit()
    elif browser == 'Firefox':
        driver = webdriver.Firefox()
        driver.implicitly_wait(5)  # Set an implicit wait
        #driver.delete_all_cookies()
        print("<<<<<<<<<<<<< Launching Chrome browser >>>>>>>>>>>>>")
        yield
        print(':::::::::::::::Tearing down the browser::::::::::::::')
    return driver

@pytest.fixture()
def browser(request):
    # This fixture retrieves the browser type from the command line option and returns it.
    return request.config.getoption("--browser", default="chrome")


##### pytest HTML report #####

def pytest_html_report_title(report):
    report.title = "My Custom Report Title"


@pytest.hookimpl(optionalhook=True)
def pytest_configure(config):
    config._metadata = {
        "Project Name": "My Project",
        "Module Name": "Login",
        "Tester": "Shubham Pawar"}