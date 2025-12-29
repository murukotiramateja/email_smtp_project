import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
EMAIL_HOST = os.getenv("EMAIL_HOST")
EMAIL_PORT = int(os.getenv("EMAIL_PORT"))
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
recipients = ["teja63056@gmail.com",
              "bysanisrilalitha@gmail.com",
              "bhavanasadhu2004@gmail.com"]
message = """Subject: Python Training Notification

Hello,

This is your friend Teja.

How are you?

Regards,
Teja
tejareddumurukoti@gmail.com
8639135309
"""
server = smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
server.starttls()
server.login(EMAIL_USER, EMAIL_PASSWORD)
for receiver in recipients:
    server.sendmail(EMAIL_USER, receiver, message)
    print(f"Email sent successfully to {receiver}")
server.quit()