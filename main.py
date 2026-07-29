import random
import smtplib
import datetime as dt
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()
MY_EMAIL = os.getenv("MY_EMAIL") or ""
PASSWORD = os.getenv("PASSWORD") or ""

if not MY_EMAIL or not PASSWORD:
    raise ValueError("MY_EMAIL и PASSWORD должны быть установлены в файле .env")
now = dt.datetime.now()
today_day = now.day
today_month = now.month

try:
    data = pd.read_csv("birthdays.csv")
except FileNotFoundError:
    print("birthdays.csv not found")
else:
    birthdays_dict = {(data_row.month, data_row.day): data_row for (index, data_row) in data.iterrows()}

    if (today_month, today_day) in birthdays_dict:
        file_path = f"letter_templates/letter_{random.randint(1,3)}.txt"
        person = birthdays_dict[(today_month, today_day)]
        name = person["name"]
        email = person["email"]
        with open(file_path) as tmpl:
            final_letter = tmpl.read()
            letter = final_letter.replace("[NAME]", name)
        with smtplib.SMTP('smtp.gmail.com', 587) as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=PASSWORD)
            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs=email,
                msg=f"Subject:Congrats\n\n{letter}"
            )
    else:
        print("without birthdays today")
