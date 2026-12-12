##################### Extra Hard Starting Project ######################
# 1. Update the birthdays.csv
# 2. Check if today matches a birthday in the birthdays.csv
# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
# 4. Send the letter generated in step 3 to that person's email address.
import os
import pandas as pd
import datetime as dt
import random as rd
import smtplib
import ssl
from email.message import EmailMessage

send_letter = None
# 1. Replace with your 'Ethereal' or 'Mailtrap' sandbox credentials
SMTP_HOST = "smtp.ethereal.email"  # or "sandbox.smtp.mailtrap.io"
SMTP_PORT = 587
SMTP_USER = os.environ.get("MY_EMAIL")
SMTP_PASS = os.environ.get("MY_PASSWORD")

# 2. Build a properly formatted multipart message
msg = EmailMessage()
msg["Subject"] = "Happy Birthday"
msg["From"] = SMTP_USER


# date
today = dt.datetime.today()
day = today.day

with open("letter_1.txt") as file_1:
    letter_1 = file_1.read()
with open("letter_2.txt") as file_2:
    letter_2 = file_2.read()
with open("letter_3.txt") as file_3:
    letter_3 = file_3.read()

letters = [letter_1, letter_2, letter_3]

df = pd.read_csv("birthdays.csv")
birthdays = df.to_dict(orient="records")
current_day = dt.datetime.date(dt.datetime.now())

persons = [ person_email for person_email in birthdays
            if current_day.day in person_email.values() and current_day.month in person_email.values() ]

random_letter = rd.choice(letters)

# check if today somebody has birthday
for person in persons:
    if day == person.get("day"):
        msg.set_content(random_letter.replace("[NAME]", str(person.get("name"))))
        msg["To"] = person.get("email")

        # 3. Test SSL/TLS handshake, authentication, and delivery
        context = ssl.create_default_context()
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls(context=context)
            server.login(SMTP_USER, SMTP_PASS)
            server.send_message(msg)


