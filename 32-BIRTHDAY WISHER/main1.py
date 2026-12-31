##################### Normal Starting Project ######################
import os
from dotenv import load_dotenv

load_dotenv()
my_email = os.getenv("MY_EMAIL")
password = os.getenv("MY_PW")
import datetime as dt
import pandas
import random
import smtplib

today_tuple=(dt.datetime.now().month,dt.datetime.now().day)
data=pandas.read_csv(r"C:\Users\sowjn\Documents\100 days of python coding\my-projects\32-BIRTHDAY WISHER\birthdays.csv")

birthdays_dict={(data_row["month"],data_row["day"] ):data_row for (index,data_row)in data.iterrows()}

print(f"todays date is {today_tuple}")
print(f"birthdays dictionary is {list(birthdays_dict.keys())}")

if today_tuple in birthdays_dict:
    birthday_person=birthdays_dict[today_tuple]
    file_path=f"letter_templates/letter_{random.randint(1,3)}.txt"
    with open (file_path) as letter_file:
        contents=letter_file.read()
        contents=contents.replace("[NAME]",birthday_person["name"])
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=my_email,password=password)
        connection.sendmail(from_addr=my_email, to_addrs=birthday_person["email"],
                            msg=f"Subject:Happy Birthday\n\n{contents}")

else:
    print("Email not sent")