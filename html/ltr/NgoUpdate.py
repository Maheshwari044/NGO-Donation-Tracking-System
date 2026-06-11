#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb, sys, os
import mysql.connector

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# ✅ Get Form Data
form = cgi.FieldStorage()
id = form.getvalue("id")
NgoName = form.getvalue("NgoName")
Description = form.getvalue("Description")
Email = form.getvalue("Email")
PhoneNumber = form.getvalue("PhoneNumber")
Address = form.getvalue("Address")
Instagram = form.getvalue("Instagram")
Facebook = form.getvalue("Facebook")
Google = form.getvalue("Google")

# ✅ Database Connection
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# ✅ Get existing image name
mycursor.execute("SELECT LogoImage FROM NgoMaster WHERE id=%s", (id,))
old_data = mycursor.fetchone()
old_image = old_data['LogoImage'] if old_data else None

# ✅ Handle File Upload
uploadFileName = old_image  # default (keep old one)
if 'LogoImage' in form and form['LogoImage'].filename:
    fi = form['LogoImage']
    _, file_ext = os.path.splitext(fi.filename)
    uploadFileName = "Ngo" + file_ext

    upload_dir = f"C:/xampp/htdocs/NGO/html/ltr/upload/Ngo/{id}"
    os.makedirs(upload_dir, exist_ok=True)

    file_path = os.path.join(upload_dir, uploadFileName)
    with open(file_path, 'wb') as f:
        f.write(fi.file.read())

# ✅ Update Query
query = """
UPDATE NgoMaster 
SET NgoName=%s, Description=%s, Email=%s, PhoneNumber=%s, 
    Address=%s, LogoImage=%s, Instagram=%s, Facebook=%s, Google=%s
WHERE id=%s
"""
values = (NgoName, Description, Email, PhoneNumber, Address, uploadFileName,
          Instagram, Facebook, Google, id)
mycursor.execute(query, values)
mydb.commit()

# ✅ Success Message
print("""
<script>
    alert("NGO details updated successfully!");
    location.href="NgoList.py";
</script>
""")

mydb.close()
