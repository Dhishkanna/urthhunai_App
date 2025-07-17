from selenium.webdriver.common.by import By
import time

email_id = "/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.EditText[1]"

password_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText[2]"

login_id = "//android.widget.Button[@content-desc='Login']"
profile_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[5]"

edit_icon_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[1]/android.widget.Button"
# Altmobile_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View/android.widget.EditText[2]"
#/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText[2]"
#/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText[2]"
#/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText[2]"
#/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText[2]"
#/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText[2]"
#/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText[2]"
#/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText[2]"
#/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText[2]"
#/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]/android.view.View/android.widget.EditText[2]"
#"/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View/android.widget.EditText[2]"
Altmobile_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View/android.widget.EditText[2]"
MobNum_id ="//android.view.View[@content-desc='Current Location : Highest Education : Ready to care old person : Are you Physically Challenged : ']/android.widget.EditText[2]"
job_id="//android.view.View[@content-desc='Current Location : Highest Education : Ready to care old person : Are you Physically Challenged : ']/android.widget.EditText[4]"
current_add_id="//android.view.View[@content-desc='Current Location : Highest Education : Ready to care old person : Are you Physically Challenged : ']/android.widget.EditText[5]"
c_loc_id ="//android.widget.Button[@content-desc='ariyalur']"
drop_id="//android.view.View[@content-desc='Erode']"
edu_id ="//android.widget.RadioButton[@content-desc='UG']"
old_id ="(//android.widget.RadioButton[@content-desc='Yes'])[1]"
phy_id ="(//android.widget.RadioButton[@content-desc='No'])[2]"
next_id ="//android.widget.Button[@content-desc='Next']"
frs_id ="//android.widget.RadioButton[@content-desc='Fresher']"
degree_id ="//android.view.View[@content-desc='Are You Fresher/Experience : Education Details : Preferred Communication : Expected Salary : Preferred Location']/android.widget.EditText[1]"
school_id ="//android.view.View[@content-desc='Are You Fresher/Experience : Education Details : Preferred Communication : Expected Salary : Preferred Location']/android.widget.EditText[2]"
wats_id ="//android.widget.RadioButton[@content-desc='SMS']"
A_from_id ="//android.view.View[@content-desc='Are You Fresher/Experience : Education Details : Preferred Communication : Expected Salary : Preferred Location']/android.widget.EditText[1]"
A_to_id="//android.view.View[@content-desc='Are You Fresher/Experience : Education Details : Preferred Communication : Expected Salary : Preferred Location']/android.widget.EditText[2]"
# p_loc_id ="//android.view.View[@content-desc='Are You Fresher/Experience : Education Details : Preferred Communication : Expected Salary : Preferred Location']/android.view.View[3]/android.view.View"
p_loc_id="//android.widget.Button[@content-desc='Select']"
p_cho_id ="//android.view.View[@content-desc='Tirunelveli']"
p_add_id="//android.view.View[@content-desc='Are You Fresher/Experience : Education Details : Preferred Communication : Expected Salary : Preferred Location']/android.widget.Button[1]"
e_next_id ="//android.widget.Button[@content-desc='Next']"
resume_id ="//android.view.View[@content-desc='Resume : Resume.pdf Self Intro : (Optional) Self Intro.mp4']/android.view.View[2]"
resume_loc_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/androidx.drawerlayout.widget.DrawerLayout/android.widget.ScrollView/android.widget.FrameLayout/android.widget.FrameLayout[2]/android.widget.LinearLayout/android.view.ViewGroup/android.widget.GridView/android.widget.LinearLayout[3]/android.widget.LinearLayout/android.widget.LinearLayout/android.widget.LinearLayout[1]/android.widget.TextView"
submit_id="//android.widget.Button[@content-desc='Submit']"



class profileclass():

    def __init__(self,driver):
        self.driver = driver
      # def clickprofile(self,name,code,amb,ambtwo,job,add,cadd,degree,school,sal,to_sal,p_loc):
      #   def clickprofile(self,name,code,amb,ambtwo,job,add,cadd,degree,school,sal,to_sal,p_loc):

    def clickph(self,name,code):
        self.driver.find_element(By.XPATH,email_id).click()
        print("click")
        self.driver.find_element(By.XPATH,email_id).send_keys(name)
        print("pass")
        self.driver.find_element(By.XPATH,password_id).click()
        print("click")
        self.driver.find_element(By.XPATH,password_id).send_keys(code)
        print("pass")
        self.driver.back()
        time.sleep(3)
        print("cred  pass")
        self.driver.find_element(By.XPATH,login_id).click()
        print("login clicked")
        time.sleep(5)


    def clickprofile(self,amb,amb_two,job,cadd,degree,school,sal,to_sal):

        self.driver.find_element(By.XPATH,profile_id).click()
        print("click")
        time.sleep(5)
        self.driver.find_element(By.XPATH,edit_icon_id).click()
        print("click")
        time.sleep(5)
        print("pass")
        # self.driver.find_element(By.XPATH,Altmobile_id).get(2).click()
        self.driver.find_element(By.CLASS_NAME,Altmobile_id).click()
        print("mobile")
        self.driver.find_element(By.CLASS_NAME,Altmobile_id).get(2).send_keys(amb)
        print("pass")
        # self.driver.find_element(By.XPATH,MobNum_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,MobNum_id).send_keys(amb_two)
        # print("pass")
        # self.driver.find_element(By.XPATH,job_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,job_id).send_keys(job)
        # print("pass")
        # self.driver.find_element(By.XPATH,c_loc_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,drop_id).click()
        # print("pass")
        #
        # self.driver.find_element(By.XPATH,current_add_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,current_add_id).send_keys(cadd)
        # print("pass")
        # self.driver.find_element(By.XPATH,edu_id).click()
        # print("click")
        #
        # self.driver.find_element(By.XPATH,old_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,phy_id ).click()
        # print("click")
        # self.driver.find_element(By.XPATH,next_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,frs_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,degree_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,degree_id).send_keys(degree)
        # print("pass")
        # self.driver.find_element(By.XPATH,school_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,school_id).send_keys(school)
        # print("pass")
        # self.driver.find_element(By.XPATH,wats_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,A_from_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,A_from_id).send_keys(sal)
        # print("pass")
        # self.driver.find_element(By.XPATH,A_to_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,A_to_id).send_keys(to_sal)
        # print("wait")
        # self.driver.find_element(By.XPATH,p_add_id).click()
        # print("click")
        # time.sleep(5)
        # self.driver.find_element(By.XPATH,p_loc_id).click()
        # print("click")
        # time.sleep(5)
        # # self.driver.find_element(By.XPATH,p_loc_id).send_keys(p_loc)
        # print("pass")
        # self.driver.find_element(By.XPATH,p_cho_id).click()
        # print("pass")
        # time.sleep(5)
        # self.driver.find_element(By.XPATH,e_next_id).click()
        # print("click")
        # time.sleep(5)
        # self.driver.find_element(By.XPATH,resume_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,resume_loc_id).click()
        # print("click")
        # self.driver.find_element(By.XPATH,submit_id).click()
        # print("click")
        # print("cred  pass")
        time.sleep(10)

