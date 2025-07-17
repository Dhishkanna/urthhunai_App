import pytest
import time
from Pages.Home import homeclass



@pytest.mark.usefixtures("setup")
class homeclass:
    def Homeclass(self):
        homeobject = homeclass(self.driver)
        print("Cred passed")
        time.sleep(2)
