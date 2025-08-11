import pytest
from selenium import webdriver
from PageObject.LoginPage import LoginPage
from Utilities.readproperties import BasicAccess
from Utilities.CustomerLogger import LogGen
import time


class Test_login:
    baseURL = BasicAccess.get_app_url()
    username = BasicAccess.get_username()
    password = BasicAccess.get_password()
    logger = LogGen.loggen()  # Initialize the logger

    def test_verifyLoginPageTitle(self,setup):
        self.driver = setup  # Initialize the Chrome driver using the setup fixture
        self.driver.get(self.baseURL)
        act_title = self.driver.title
        if act_title == 'OrangeHRM':
            print("******** TestCase Passed-Home page title is verified ********")
            assert True
        else:
            assert False
            print("******** TestCase Failed - Home page title is not verified ********")

    def test_login(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.lp = LoginPage(self.driver) # Create an object instance of class i.e. 'lp' to call methods from LoginPage
        self.lp.setUsername(self.username)
        self.lp.setPassword(self.password)
        time.sleep(3)
        self.lp.clickLoginButton()
        act_title = self.driver.title
        if act_title == "OrangeHRM":
            print("******** TestCase Passed - Login is successful ********")
            assert True
        else:
            assert False
            print('******** TestCase Failed - Login is Failed ********')

    def test_logout(self, setup):
        self.driver = setup
        self.driver.get(self.baseURL)
        self.lp = LoginPage(self.driver)
        self.lp.clickProfileIcon()
        time.sleep(3)
        self.lp.clickLogoutButton()
        act_title = self.driver.title
        if act_title == 'OrangeHRM':
            print('******** TestCase Passed - Logout is successful ********')
            assert True
        else:
            print('******** TestCase Failed - Logout is Failed ********')
            assert False



