import pytest
import time
from Pages.Login import loginclass
from Pages.Home import homeclass



@pytest.mark.usefixtures("setup")
class Test_login:
    def test_login(self):

        loginobject = loginclass(self.driver)
        loginobject.clickphone("dinione@gmail.com","Test@123")
        print("Cred passed")
        time.sleep(2)

class homeclass:
    def Homeclass(self):
        homeobject = homeclass(self.driver)
        print("Cred passed")
        time.sleep(2)
