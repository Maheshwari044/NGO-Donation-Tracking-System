#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb, sys, os
import mysql.connector

# ✅ Enable error debugging
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

# ✅ Get form data
form = cgi.FieldStorage()

NgoName = form.getvalue("NgoName", "").strip()
Description = form.getvalue("Description", "").strip()
Email = form.getvalue("Email", "").strip()
PhoneNumber = form.getvalue("PhoneNumber", "").strip()
Address = form.getvalue("Address", "").strip()
Instagram = form.getvalue("Instagram", "").strip()
Facebook = form.getvalue("Facebook", "").strip()
Google = form.getvalue("Google", "").strip()

# ✅ File handling (SAFE check — avoids TypeError)
uploadFileName = "default.png"
fi = None

if "LogoImage" in form:
    field_item = form["LogoImage"]
    # only proceed if file uploaded
    if hasattr(field_item, "filename") and field_item.filename:
        fi = field_item
        _, file_ext = os.path.splitext(field_item.filename)
        uploadFileName = "Ngo" + file_ext

# ✅ Database connection
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

# ✅ Insert record
query = """
INSERT INTO NgoMaster 
(NgoName, Description, Email, PhoneNumber, Address, LogoImage, Instagram, Facebook, Google)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
"""
values = (
    NgoName,
    Description,
    Email,
    PhoneNumber,
    Address,
    uploadFileName,
    Instagram,
    Facebook,
    Google
)

mycursor.execute(query, values)
mydb.commit()
Ngo_id = mycursor.lastrowid

# ✅ Save uploaded file safely
if fi is not None and hasattr(fi, "filename") and fi.filename:
    upload_dir = f"C:/xampp/htdocs/NGO/html/ltr/upload/Ngo/{Ngo_id}"
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, uploadFileName)
    with open(file_path, "wb") as f:
        f.write(fi.file.read())

# ✅ Success message + redirect
print(f"""
<html>
<head>
    <meta http-equiv="refresh" content="0;url=NgoList.py?msg=added">
</head>
<body>
<script>
    alert("NGO added successfully!");
</script>
</body>
</html>
""")

mydb.close()
