from selenium.webdriver.common.by import By
import time


homepage_id = "/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[2]"
jobs_id ="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[3]"
notification_id = "/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[4]"
profile_id="/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.View/android.view.View/android.view.View/android.view.View/android.view.View[5]"

class homeclass():

      def __init__(self,driver):
        self.driver = driver

        self.driver.find_element(By.XPATH,homepage_id).click()
        print("click")
        time.sleep(3)
        self.driver.find_element(By.XPATH,notification_id ).click()
        print("click")
        time.sleep(3)
        self.driver.find_element(By.XPATH,profile_id).click()
        print("click")
        time.sleep(3)
        self.driver.find_element(By.XPATH,jobs_id).click()
        print("click")
        time.sleep(3)

        self.driver.find_element(By.XPATH,login_id).click()
        print("success")

        time.sleep(30)
