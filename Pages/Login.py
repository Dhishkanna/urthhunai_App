from selenium.webdriver.common.by import By
import time



email_id = "/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.EditText[1]"

password_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText[2]"

login_id = "//android.widget.Button[@content-desc='Login']"

jobs_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[3]"

notification_id = "/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[4]"

profile_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[5]"

logout_id="//android.view.View[@content-desc='Logout']"
logout_yes_id="//android.widget.Button[@content-desc='Yes']"


class loginclass():

    def __init__(self,driver):
        self.driver = driver

    def clickphone(self,name,code):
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
        self.driver.find_element(By.XPATH,jobs_id ).click()
        print("click")
        self.driver.find_element(By.XPATH,notification_id).click()
        print("pass")
        self.driver.find_element(By.XPATH,profile_id).click()
        print("pass")
        self.driver.find_element(By.XPATH,logout_id).click()
        self.driver.find_element(By.XPATH,logout_yes_id).click()
        print("Logout")
        time.sleep(5)



