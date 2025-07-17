import pytest
import time
from Pages.Edit_Profile import profileclass

@pytest.mark.usefixtures("setup")
class Test_profileclass:
    def test_profileclass(self):
        profileobject = profileclass(self.driver)
        profileobject.clickph("tamil23@gmail.com","Test@125")
        print("Cred passed done ")

        profileobject = profileclass(self.driver)
        profileobject.clickprofile("5646546648","1234567823","developer","Madurai","MCA","SKP SCHOOL","100000","150000")
        time.sleep(10)
            # profileobject = profileclass(self.driver)
            # profileobject.clickprofile("5646546648","1234567823","developer","Madurai","MCA","SKP SCHOOL","100000","150000",)
            # print("Cred passed done ")

       # profileobject.click

       # ph("tamil23@gmail.com","Test@125""5646546648","1234567823","developer","Madurai","MCA","SKP SCHOOL","100000","150000",)
       # print("Cred passed done ")

