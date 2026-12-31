import random

import smtplib
import os
from dotenv import load_dotenv

load_dotenv()
my_email= os.getenv("MY_EMAIL")
password = os.getenv("my_pw")
email = os.getenv("email")
# with smtplib.SMTP("smtp.gmail.com",587) as connection:
#     connection.starttls()
#     connection.login(user=my_email,password=password)
#     connection.sendmail(from_addr=my_email, to_addrs="sowjnyah7@gmail.com", msg="Subject:Hello\n\nThis is the body of my email")

import datetime as dt
from multiprocessing import connection

now=dt.datetime.now()
# print(now.weekday())
# dob=dt.datetime(year=2008,month=1,day=10)

weekday=now.weekday()
if weekday==0:
    with open("quotes.txt") as quote_file:
        all_quotes=quote_file.readlines()
        quote=random.choice(all_quotes)
    print(quote)
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=my_email,password=password)
        connection.sendmail(from_addr=my_email, to_addrs="email", msg=f"Subject:Monday Motivation\n\n{quote}")





