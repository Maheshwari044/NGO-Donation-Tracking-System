#!C:/Python310/python.exe
import mysql.connector
import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import sys
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# --- Database Connection ---
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo"
    )
    cursor = mydb.cursor(dictionary=True)
except Exception as e:
    print(f"❌ Database connection failed: {e}")
    sys.exit()

# --- Fetch users having birthday today ---
query = """
SELECT FullName, Email, dob 
FROM registration 
WHERE DATE_FORMAT(dob, '%m-%d') = DATE_FORMAT(CURDATE(), '%m-%d')
"""
cursor.execute(query)
users = cursor.fetchall()

if not users:
    print("No birthdays today 🎈")
    cursor.close()
    mydb.close()
    sys.exit()

print(f"🎉 Found {len(users)} user(s) having birthday today")

# --- Email Configuration ---
sender_email = "maheshwarishevale90@gmail.com"
sender_password = "huow bxis wbwi ngev"  # Gmail App Password

# --- SMTP Setup ---
try:
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, sender_password)
except Exception as e:
    print(f"❌ Email server connection failed: {e}")
    sys.exit()

# --- Send Emails ---
for user in users:
    name = user["FullName"]
    recipient = user["Email"]

    subject = f"🎂 Happy Birthday, {name}! from Sparsh NGO"
    body = f"""
Dear {name},

Wishing you a very Happy Birthday! 🎉
May your day be filled with happiness and love.

If you'd like to make your special day even more special,
you can donate today and spread joy to others 💖

👉 Donate Now: http://localhost/NGO/SpecialDonation.py

With warm wishes,  
Team Sparsh 🌸
"""

    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = recipient

    try:
        server.send_message(msg)
        print(f"✅ Birthday email sent to {name} ({recipient})")
    except Exception as e:
        print(f"❌ Failed to send email to {name}: {e}")

# --- Close all connections ---
server.quit()
cursor.close()
mydb.close()

print("\nAll emails processed successfully ✅")