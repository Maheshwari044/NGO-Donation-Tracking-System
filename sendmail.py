#!C:\Python310\python.exe
import cgi, cgitb, os
cgitb.enable()
print("Content-Type: text/html\n")
import smtplib
import random
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Step 1: Generate a random 6-digit OTP
otp = str(random.randint(100000, 999999))

# Step 2: Email configuration
sender_email = "maheshwarishevale90@gmail.com"
receiver_email = "snehaljadhav852004@gmail.com"
password = "huow bxis wbwi ngev"  # Use App Password, not your Gmail password!

# Step 3: Create the email content
subject = "Your OTP Verification Code"
body = f"Your One-Time Password (OTP) is: {otp}\n\nPlease do not share this with anyone."

# Step 4: Build the message
message = MIMEMultipart()
message["From"] = sender_email
message["To"] = receiver_email
message["Subject"] = subject
message.attach(MIMEText(body, "plain"))

# Step 5: Send the email
try:
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, password)
        server.send_message(message)
        print("OTP sent successfully!")
except Exception as e:
    print("Error:", e)
