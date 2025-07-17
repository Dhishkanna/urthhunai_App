import pytest
import time
from Pages.Login import loginclass



@pytest.mark.usefixtures("setup")
class Test_login:
    def test_login(self):
        for i in range(len(df)):
            print(f"Iteration {i + 1} - ")
            loginobject = loginclass(self.driver)
            loginobject.clickphone(str(df["email"][i]),str(df["pwd"][i]))
            print("Cred passed")
            time.sleep(10)


