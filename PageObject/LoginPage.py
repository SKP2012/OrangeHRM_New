from selenium import webdriver
from selenium.webdriver.common.by import By



class LoginPage:
    #creating variables of page elements by using locators. It will help us while creating methods for actions on the page.
    username_name = 'username'
    password_name = 'password'
    login_button_xpath = '//*[@id="app"]/div[1]/div/div[1]/div/div[2]/div[2]/form/div[3]/button'
    profile_icon_xpath = '//*[@id="app"]/div[1]/div[1]/header/div[1]/div[3]/ul/li'
    logout_button_linktxt = "Logout"

    def __init__(self, driver):
        self.driver = driver  # to use the driver instance in methods

    def setUsername(self, username):
        self.driver.find_element(By.NAME, self.username_name).clear()
        self.driver.find_element(By.NAME, self.username_name).send_keys(username)

    def setPassword(self, password):
        self.driver.find_element(By.NAME, self.password_name).clear()
        self.driver.find_element(By.NAME, self.password_name).send_keys(password)

    def clickLoginButton(self):
        self.driver.find_element(By.XPATH, self.login_button_xpath).click()

    def clickProfileIcon(self):
        self.driver.find_element(By.XPATH,self.profile_icon_xpath).click()

    def clickLogoutButton(self):
        self.driver.find_element(By.LINK_TEXT, self.logout_button_linktxt).click()


