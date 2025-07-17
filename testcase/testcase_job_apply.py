import pytest
import time
from Pages.Job_Apply import job_applyclass



@pytest.mark.usefixtures("setup")
class Test_job_apply:
    def test_job_apply(self):

        j_applyobject = job_applyclass(self.driver)
        j_applyobject.clickphone("dinione@gmail.com","Test@123")
        print("Cred passed")
        time.sleep(2)



