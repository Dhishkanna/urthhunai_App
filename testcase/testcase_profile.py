import pytest
import time
from Pages.Profile import profileclass

# @pytest.mark.usefixtures("setup")
# class Test_profileclass:
#     def test_profileclass(self):
#         profileobject = profileclass(self.driver)
#         profileobject.clickph("demo1@gmail.com","Test@123")
#         print("Cred passed done ")
#         profileobject = profileclass(self.driver)
#         profileobject.clickprofile("5646546648","1234567823","developer","Chennai","Madurai","MCA","SKP SCHOOL","100000","150000","Chennai")
#         time.sleep(10)


import gspread
from oauth2client.service_account import ServiceAccountCredentials
import pandas as pd

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
credentials = ServiceAccountCredentials.from_json_keyfile_name("C:\\Users\\DhineshkumarK\\Downloads\\app-data-411007-96da13bf6a8d.json", scope)
gc = gspread.authorize(credentials)
spreadsheet_title = 'App User'
worksheet = gc.open(spreadsheet_title).get_worksheet(4)
df = pd.DataFrame(worksheet.get_all_records())
print(df)
df1 = pd.DataFrame(worksheet.post_all_records())
print(df1)
@pytest.mark.usefixtures("setup")
class Test_profileclass:
    def test_profileclass(self):


         for i in range(3,len(df)):
           for j in range(len(df1)):
            print(f"Iteration {i + 1} - ")
            print(f"Iteration {j + 1} - ")
            profileobject = profileclass(self.driver)
            profileobject.clickph(str(df["name"][i]),str(df["email"][i]),str(df["pwd1"][i]),str(df["pwd2"][i]))
            # profileobject.clickph(str(df["name"][i]),str(df["code"][i]))
            profileobject.clickprofile(int(df["amb"][i]),int(df["amb_two"][i]),str(df["job"][i]),str(df["city"][i]),str(df["cadd"][i]),str(df["degree"][i]),str(df["school"][i]),int(df["sal"][i]),int(df["to_sal"][i]),str(df["pcity"][i]))
            profileobject.clickresult(str(df1["result"]+[j]))
            print("Cred passed")
            time.sleep(10)

# worksheet = sheet.get_worksheet(0)  # Get the first worksheet, change the index accordingly
# worksheet.update([df.columns.values.tolist()] + df.values.tolist())
