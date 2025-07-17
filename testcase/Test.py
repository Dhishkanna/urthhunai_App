

  def clickph(self,name,code):
        def pass_(self,aaa,aab):
            self.driver.find_element(By.XPATH,aaa).click()
            print("click")
            self.driver.find_element(By.XPATH,aaa).send_keys(aab)
            print("pass")



import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
credentials = ServiceAccountCredentials.from_json_keyfile_name("C:\\Users\\DhineshkumarK\\Downloads\\app-data-411007-96da13bf6a8d.json", scope)
gc = gspread.authorize(credentials)
spreadsheet_title = 'App User'
worksheet = gc.open(spreadsheet_title).get_worksheet(3)
df = pd.DataFrame(worksheet.get_all_records())
print(df)

@pytest.mark.usefixtures("setup")
class Test_profileclass:
    def test_profileclass(self):


         for i in range(len(df)):
            print(f"Iteration {i + 1} - ")
            profileobject = profileclass(self.driver)
            profileobject.clickApp(str(df["name"][i]),str(df["email"][i]),str(df["pwd1"][i]),str(df["pwd2"][i]))
            profileobject.clickprofile(int(df["amb"][i]),int(df["amb_two"][i]),str(df["job"][i]),str(df["degree"][i]),str(df["school"][i]),int(df["sal"][i]),int(df["to_sal"][i]))

            print("Cred passed")
            time.sleep(10)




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


