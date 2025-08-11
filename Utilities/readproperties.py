#create methods for each config variables
# Importing configparser to read .ini file

import configparser
import os

config = configparser.RawConfigParser()
config.read(os.path.abspath("D:\pythonProject4\OrangeHRM\Configurations\config.ini"))


class BasicAccess:
    @staticmethod
    def get_app_url():
        url = config.get('Common Info', 'baseURL')  # Get the base URL from the config file
        return url

    @staticmethod
    def get_username():
        username = config.get('Common Info', 'username')
        return username

    @staticmethod
    def get_password():
        password = config.get('Common Info', 'password')
        return password
