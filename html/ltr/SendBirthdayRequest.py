#!C:/Python310/python.exe
import cgi, cgitb, smtplib, sys
from email.mime.text import MIMEText

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
email = form.getvalue("email")
name = form.getvalue("name")

if not email or not name:
    print("<script>alert('Invalid Request!');window.location='ViewBirthdayDonors.py';</script>")
    sys.exit()

sender_email = "maheshwarishevale90@gmail.com"
sender_password = "huow bxis wbwi ngev"  # Gmail app password

subject = f"🌸 Dear {name}, A Special Request from Sparsh NGO"
body = f"""
Dear {name},

🌼 Sparsh NGO wishes you a very Happy Birthday! 🎂

On your special day, would you like to make a difference by donating 
to those in need? Your small contribution can bring a big smile 
to someone’s face today 💖

👉 Click here to Donate Now: http://localhost/NGO/SpecialDonation.py

With love and gratitude,  
Team Sparsh 💫
"""

try:
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, sender_password)
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = email

    server.send_message(msg)
    server.quit()

    print(f"<script>alert('✅ Request sent to {name} successfully!');window.location='ViewBirthdayDonars.py';</script>")

except Exception as e:
    print(f"<script>alert('❌ Failed to send email: {e}');window.location='ViewBirthdayDonars.py';</script>")