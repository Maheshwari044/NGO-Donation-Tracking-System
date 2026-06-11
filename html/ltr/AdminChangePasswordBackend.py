#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
Email = form.getvalue("Email")
OldPassword = form.getvalue("OldPassword")
NewPassword = form.getvalue("NewPassword")
ConfirmPassword = form.getvalue("ConfirmPassword")

# --- Database Connection ---
mydb = mysql.connector.connect(
    host="localhost", user="root", password="", database="ngo", use_pure=True
)
cur = mydb.cursor()

# --- Verify Old Password ---
cur.execute("SELECT * FROM admin_login WHERE Email=%s AND Password=%s", (Email, OldPassword))
data = cur.fetchone()

if not data:
    print("""
    <script>
        alert('Invalid Email or Old Password!');
        window.location.href='AdminChangePassword.html';
    </script>
    """)
elif NewPassword != ConfirmPassword:
    print("""
    <script>
        alert('New Password and Confirm Password do not match!');
        window.location.href='AdminChangePassword.html';
    </script>
    """)
else:
    # --- Update Password ---
    cur.execute("UPDATE admin_login SET Password=%s WHERE Email=%s", (NewPassword, Email))
    mydb.commit()
    print("""
    <script>
        alert('Password Changed Successfully!');
        window.location.href='DonorMaster.py';
    </script>
    """)

mydb.close()
