from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time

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

class signupclass():

    def __init__(self,driver):
        self.driver = driver

        self.driver.find_element(By.XPATH,login_id).click()
        print("login click")
        time.sleep(5)
        try:
            self.driver.find_element(By.XPATH,Create_id).click()
        except:
            print("pass")
            
        time.sleep(10)
    def clickApp(self,name,code,poco,mi):

        self.driver.find_element(By.XPATH,username_id).click()
        print("click")
        self.driver.find_element(By.XPATH,username_id).send_keys(name)
        print("pass")
        self.driver.find_element(By.XPATH,email_id).click()
        print("click")
        self.driver.find_element(By.XPATH,email_id).send_keys(code)
        print("pass")
        self.driver.find_element(By.XPATH,password_id).click()
        print("click")
        self.driver.find_element(By.XPATH,password_id).send_keys(poco)
        print("pass")
        self.driver.find_element(By.XPATH,new_pass_id).click()
        print("click")
        self.driver.find_element(By.XPATH,new_pass_id).send_keys(mi)
        print("pass")
        time.sleep(3)
        self.driver.back()
        print("cred  pass")
        self.driver.find_element(By.XPATH,Signup_id).click()
        print("Signup clicked")
        time.sleep(5)
        self.driver.find_element(By.XPATH,profile_id).click()
        print("pass")
        time.sleep(5)
        self.driver.find_element(By.XPATH,logout_id).click()
        time.sleep(2)
        self.driver.find_element(By.XPATH,logout_yes_id).click()
        print("Logout")
        time.sleep(5)


