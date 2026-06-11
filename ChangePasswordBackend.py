#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, cgi, cgitb, mysql.connector, smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

print("Content-Type:text/html; charset=utf-8\n")

# --- Get Form Data ---
form = cgi.FieldStorage()
uid = form.getvalue("uid")
old_pass = form.getvalue("old_password")
new_pass = form.getvalue("new_password")
confirm_pass = form.getvalue("confirm_password")

def show_alert(message, redirect_url):
    """Show alert and redirect"""
    print(f"""
    <script>
        alert("{message}");
        window.location.href = "{redirect_url}";
    </script>
    """)
    exit()

# --- Validate Input ---
if not uid or not old_pass or not new_pass or not confirm_pass:
    show_alert("⚠️ All fields are required!", f"ChangePassword.py?uid={uid}")

if new_pass != confirm_pass:
    show_alert("❌ New passwords do not match!", f"ChangePassword.py?uid={uid}")

# --- Connect to Database ---
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo"
    )
    cur = mydb.cursor(dictionary=True)

    # --- Check old password ---
    cur.execute("SELECT Email, Password, FullName FROM registration WHERE id=%s", (uid,))
    user = cur.fetchone()

    if not user:
        show_alert("❌ User not found!", f"ChangePassword.py?uid={uid}")

    if user["Password"] != old_pass:
        show_alert("❌ Incorrect old password!", f"ChangePassword.py?uid={uid}")

    # --- Update password ---
    cur.execute("UPDATE registration SET Password=%s WHERE id=%s", (new_pass, uid))
    mydb.commit()

    # --- Send Confirmation Email ---
    sender_email = "maheshwarishevale90@gmail.com"
    receiver_email = user["Email"]
    app_password = "huow bxis wbwi ngev"  # Gmail app password (not normal password)

    subject = "Password Changed Successfully"
    body = f"""
    Dear {user['FullName']},

    Your NGO account password has been changed successfully.

    If this was not you, please contact our support team immediately.

    Regards,
    NGO Support Team
    """

    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.send_message(msg)
    except Exception as e:
        print(f"<script>alert('Password updated but email could not be sent: {e}');</script>")

    cur.close()
    mydb.close()

    # --- Success message + redirect ---
    show_alert("✅ Password changed successfully! A confirmation email has been sent.", f"Profile.py?uid={uid}")

except Exception as e:
    show_alert(f"⚠️ Database Error: {e}", f"ChangePassword.py?uid={uid}")
