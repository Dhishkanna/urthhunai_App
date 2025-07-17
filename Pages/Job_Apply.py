from selenium.webdriver.common.by import By
import time



email_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.EditText[1]"

password_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.widget.EditText[2]"

login_id = "//android.widget.Button[@content-desc='Login']"

job_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.widget.ScrollView/android.view.View/android.view.View/android.view.View[2]"

back_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[1]/android.widget.Button"
Apply_but_id="//android.widget.Button[@content-desc='Apply']"

class job_applyclass():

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
        time.sleep(3)
        self.driver.back()
        # driver.hide_keyboard()
        print("cred  pass")
        self.driver.find_element(By.XPATH,login_id).click()
        print("login clicked")
        time.sleep(5)
        self.driver.find_element(By.XPATH,job_id).click()
        print("click")
        time.sleep(5)
        self.driver.find_element(By.XPATH,Apply_but_id).click()
        print("click")
        time.sleep(5)
        self.driver.find_element(By.XPATH,back_id).click()
        print("click")
