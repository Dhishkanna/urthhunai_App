from selenium.webdriver.common.by import By
import time

email_id = "/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.EditText[1]"
password_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText[2]"
login_id = "//android.widget.Button[@content-desc='Login']"
Search_button_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[1]/android.widget.Button"
in_search_text_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText"
in_search_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText/android.widget.Button"
job_id="//android.view.View[@content-desc='java Trainer dev solutions 8']"
Apply_id="//android.widget.Button[@content-desc='Apply']"
back_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[1]/android.widget.Button"

class S_loginclass():
    def __init__(self,driver):
        self.driver = driver

    def clickapp(self,nam,code):
        self.driver.find_element(By.XPATH,email_id).click()
        print("click")
        self.driver.find_element(By.XPATH,email_id).send_keys(nam)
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
        time.sleep(10)
#
# class search_jobclass():
#      def __init__(self,driver):
#           self.driver = driver
    def clickjob(self,jio):
        self.driver.find_element(By.XPATH,Search_button_id).click()
        print("search click")
        time.sleep(5)
        self.driver.find_element(By.XPATH,in_search_text_id).click()
        time.sleep(5)
        self.driver.find_element(By.XPATH,in_search_text_id).send_keys(jio)
        print("pass")
        self.driver.find_element(By.XPATH,in_search_id).click()
        print("enter search button")
        time.sleep(5)
        self.driver.find_element(By.XPATH,job_id).click()
        time.sleep(5)

        self.driver.find_element(By.XPATH,Apply_id).click()
        print("Applied")
        self.driver.find_element(By.XPATH,back_id).click()
        print("click")
        time.sleep(10)

