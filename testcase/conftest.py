import pytest
from appium import webdriver
import os

path = os.getcwd()


@pytest.fixture(scope='class')
def setup(request):
    desiredcapabilities = {
        "appium:platformName": "Android",
        "appium:deviceName": "Tablet",
        "appium:app": "C:\\Users\\DhineshkumarK\\Downloads\\app-release 8.apk",
        # #"automationName": "To Run the Complete Flow",
        # "appWaitActivity":"com.evstest.kidscustomerapp.HomeActivity",
        # "adbExecTimeout": 50000,
        "noReset": "true",
        "fullReset": "false"
    }

    driver = webdriver.Remote("http://localhost:4723/wd/hub", desiredcapabilities)

    driver.implicitly_wait(7)

    request.cls.driver = driver

    print('The Request is Accepted')


