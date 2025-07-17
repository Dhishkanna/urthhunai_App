from selenium.webdriver.common.by import By
import time
from selenium.common.exceptions import NoSuchElementException
from Pages.Scroll import scroll_until_element_found
#
# email_id = "/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.EditText[1]"
#
# password_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText[2]"
#
# login_id = "//android.widget.Button[@content-desc='Login']"
login_id ="//android.widget.Button[@content-desc='Create Account']"
Create_id ="//android.widget.Button[@content-desc='Create Account']"
email_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText[2]"
username_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText[1]"
password_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText[3]"
new_pass_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText[4]"
Signup_id ="//android.widget.Button[@content-desc='Sign Up']"
profile_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[5]"
logout_id ="//android.view.View[@content-desc='Logout']"
logout_yes_id ="//android.widget.Button[@content-desc='Yes']"


profile_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[5]"
edit_icon_id ="//android.view.View[@content-desc='Edit My profile']"
Altmobile_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View/android.widget.EditText[2]"
MobNum_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View/android.widget.EditText[3]"
job_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View/android.widget.EditText[4]"
current_add_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View/android.widget.EditText[5]"
c_loc_id ="//android.widget.Button[@content-desc='Select']"
drop_id="//android.view.View[@content-desc='Dindigul']"
edu_id ="//android.widget.RadioButton[@content-desc='UG']"
old_id ="(//android.widget.RadioButton[@content-desc='Yes'])[1]"
phy_id ="(//android.widget.RadioButton[@content-desc='No'])[2]"
next_id ="//android.widget.Button[@content-desc='Next']"
frs_id ="//android.widget.RadioButton[@content-desc='Fresher']"
school_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View//android.view.View/android.view.View/android.view.View/android.widget.EditText[2]"
degree_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View//android.view.View/android.view.View/android.view.View/android.widget.EditText[1]"
wats_id ="//android.widget.RadioButton[@content-desc='SMS']"
A_from_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View//android.view.View/android.widget.EditText[1]"
A_to_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View//android.view.View/android.widget.EditText[2]"
p_loc_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View"
e_next_id ="//android.widget.Button[@content-desc='Next']"
resume_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.view.View/android.view.View//android.view.View[2]"
resume_loc_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/androidx.drawerlayout.widget.DrawerLayout/android.widget.ScrollView/android.widget.FrameLayout/android.widget.FrameLayout[2]/android.widget.LinearLayout/android.view.ViewGroup/android.widget.GridView/android.widget.LinearLayout[3]/android.widget.LinearLayout/android.widget.LinearLayout"
submit_id="//android.widget.Button[@content-desc='Submit']"
result="pass"




    # def __init__(self,driver):
    #     self.driver = driver

    # def clickph(self,name,code):
    #     self.driver.find_element(By.XPATH,email_id).click()
    #     print("click")
    #     self.driver.find_element(By.XPATH,email_id).send_keys(name)
    #     print("pass")
    #     self.driver.find_element(By.XPATH,password_id).click()
    #     print("click")
    #     self.driver.find_element(By.XPATH,password_id).send_keys(code)
    #     print("pass")
    #     time.sleep(3)
    #     self.driver.back()
    #     print("cred  pass")
    #     self.driver.find_element(By.XPATH,login_id).click()
    #     print("login clicked")
    #     time.sleep(5)
class profileclass():

     def __init__(self,driver):
        self.driver = driver

        self.driver.find_element(By.XPATH,login_id).click()
        print("login click")
        time.sleep(5)
        try:
         self.driver.find_element(By.XPATH,Create_id).click()
        except:
         print("pass")

     def clickph(self,name,email,pwd1,pwd2):

        self.driver.find_element(By.XPATH,username_id).click()
        print("click")
        self.driver.find_element(By.XPATH,username_id).send_keys(name)
        print("pass")
        self.driver.find_element(By.XPATH,email_id).click()
        print("click")
        self.driver.find_element(By.XPATH,email_id).send_keys(email)
        print("pass")
        self.driver.find_element(By.XPATH,password_id).click()
        print("click")
        self.driver.find_element(By.XPATH,password_id).send_keys(pwd1)
        print("pass")
        self.driver.find_element(By.XPATH,new_pass_id).click()
        print("click")
        self.driver.find_element(By.XPATH,new_pass_id).send_keys(pwd2)
        print("pass")
        time.sleep(3)
        self.driver.back()
        print("cred  pass")
        self.driver.find_element(By.XPATH,Signup_id).click()
        print("Signup clicked")
        time.sleep(5)


     def clickprofile(self,amb,amb_two,job,city,cadd,degree,school,sal,to_sal,pcity):

        self.driver.find_element(By.XPATH,profile_id).click()
        print("click")
        time.sleep(5)
        self.driver.find_element(By.XPATH,edit_icon_id).click()
        print("click")
        time.sleep(5)
        print("pass")
        self.driver.find_element(By.XPATH,Altmobile_id).click()
        print("mobile")
        self.driver.find_element(By.XPATH,Altmobile_id).send_keys(amb)
        print("pass")
        self.driver.back()
        self.driver.find_element(By.XPATH,MobNum_id).click()
        print("click")
        self.driver.find_element(By.XPATH,MobNum_id).send_keys(amb_two)
        self.driver.back()
        print("pass")
        self.driver.find_element(By.XPATH,job_id).click()
        print("click")
        self.driver.find_element(By.XPATH,job_id).send_keys(job)
        self.driver.back()
        self.driver.find_element(By.XPATH,current_add_id).click()
        print("click")
        self.driver.find_element(By.XPATH,current_add_id).send_keys(cadd)
        print("adderess pass")
        self.driver.back()
        self.driver.find_element(By.XPATH,c_loc_id).click()
        print("click")
        drop_city= f"//android.view.View[@content-desc='{city}']"
        scroll_until_element_found(self,"down",drop_city)
        self.driver.find_element(By.XPATH,drop_city).click()
        print("pass")
        scroll_until_element_found(self,"down",edu_id)
        self.driver.find_element(By.XPATH,edu_id).click()
        scroll_until_element_found(self,"down",old_id)
        print("click")
        self.driver.find_element(By.XPATH,old_id).click()
        print("click")
        self.driver.find_element(By.XPATH,phy_id ).click()
        print("click")
        scroll_until_element_found(self,"down",next_id)
        # self.driver.swipe(150, 800, 150, 100, 1000)
        self.driver.find_element(By.XPATH,next_id).click()
        print("click")
        self.driver.find_element(By.XPATH,frs_id).click()
        print("click")
        self.driver.find_element(By.XPATH,degree_id).click()
        print("click")
        self.driver.find_element(By.XPATH,degree_id).send_keys(degree)
        self.driver.back()
        print("pass")
        self.driver.find_element(By.XPATH,school_id).click()
        print("click")
        self.driver.find_element(By.XPATH,school_id).send_keys(school)
        print("pass")
        self.driver.back()
        scroll_until_element_found(self,"down",wats_id)
        # self.driver.swipe(150, 800, 150, 100, 1000)
        self.driver.find_element(By.XPATH,wats_id).click()
        scroll_until_element_found(self,"down",next_id)
        print("click")
        self.driver.find_element(By.XPATH,A_from_id).click()
        print("click")
        self.driver.find_element(By.XPATH,A_from_id).send_keys(sal)
        print("pass")
        self.driver.back()
        self.driver.find_element(By.XPATH,A_to_id).click()
        print("click")
        self.driver.find_element(By.XPATH,A_to_id).send_keys(to_sal)
        self.driver.back()
        print("wait")
        # self.driver.find_element(By.XPATH,p_add_id).click()
        # print("click")
        self.driver.swipe(150, 800, 150, 100, 1000)
        self.driver.find_element(By.XPATH,p_loc_id).click()
        time.sleep(5)
        print("pass")
        p_cho_id =f"//android.view.View[@content-desc='{pcity}']"
        scroll_until_element_found(self,"down",p_cho_id)
        self.driver.find_element(By.XPATH,p_cho_id).click()
        print("pass")
        time.sleep(5)
        self.driver.swipe(150, 800, 150, 100, 1000)
        self.driver.find_element(By.XPATH,e_next_id).click()
        print("click")
        time.sleep(5)
        self.driver.find_element(By.XPATH,resume_id).click()
        print("click")
        self.driver.find_element(By.XPATH,resume_loc_id).click()
        print("click")
        self.driver.find_element(By.XPATH,submit_id).click()
        print("click")
        print("cred  pass")
        time.sleep(10)
     def clickresult(self,result):
        print(result)
        self.driver.find_element(By.XPATH,profile_id).click()
        print("pass")
        time.sleep(5)
        self.driver.find_element(By.XPATH,logout_id).click()
        time.sleep(2)
        self.driver.find_element(By.XPATH,logout_yes_id).click()
        print("Logout")
        time.sleep(5)

