import pytest
import time
from Pages.Signup import signupclass


import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
credentials = ServiceAccountCredentials.from_json_keyfile_name("C:\\Users\\DhineshkumarK\\Downloads\\app-data-411007-96da13bf6a8d.json", scope)
gc = gspread.authorize(credentials)
spreadsheet_title = 'App User'
worksheet = gc.open(spreadsheet_title).get_worksheet(1)
df = pd.DataFrame(worksheet.get_all_records())
print(df)

@pytest.mark.usefixtures("setup")
class Test_signupclass:
    def test_signupclass(self):

        # signupobject = signupclass(self.driver)
        # signupobject.clickApp("dini","dinione@gmail.com","Test@123","Test@123")
        # print("Cred passed")
        # time.sleep(2)
         for i in range(len(df)):
            print(f"Iteration {i + 1} - ")
            signupobject = signupclass(self.driver)
            signupobject.clickApp(str(df["name"][i]),str(df["email"][i]),str(df["pwd1"][i]),str(df["pwd2"][i]))

            print("Cred passed")
            time.sleep(10)



