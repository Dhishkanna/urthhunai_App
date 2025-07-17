import time
import pytest
from selenium.webdriver.support import expected_conditions as EC

# from Pages.Search_job_Apply import search_jobclass
from Pages.Search_job_Apply import S_loginclass

@pytest.mark.usefixtures("setup")
class Test_login:
    def test_login(self):

        loginobject =S_loginclass(self.driver)
        loginobject.clickapp("dinione@gmail.com","Test@123")
        print("Cred passed1")
        time.sleep(2)

    # def Search_job_Apply(self):

        search_jobobject = S_loginclass(self.driver)
        search_jobobject.clickjob("java",)
        print("Cred passed2")
        time.sleep(2)

