#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, os, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
DonorName = form.getvalue("DonorName")
Email = form.getvalue("Email")
PhoneNo = form.getvalue("PhoneNo")
Password = form.getvalue("Password")
Address = form.getvalue("Address")
DateofBirth = form.getvalue("DateofBirth")
fi = form["ProfilePicture"]

# DB Connection
mydb = mysql.connector.connect(
    host="localhost", user="root", password="", database="ngo", use_pure=True
)
cur = mydb.cursor()

# --- Save image filename only ---
if fi.filename:
    ext = os.path.splitext(fi.filename)[1]
    uploadFileName = "abc" + ext
else:
    uploadFileName = ""

# --- Insert record ---
query = """INSERT INTO donormaster
(DonorName, Email, PhoneNo, Password, Address, DateofBirth, ProfilePicture)
VALUES (%s, %s, %s, %s, %s, %s, %s)"""
cur.execute(query, (DonorName, Email, PhoneNo, Password, Address, DateofBirth, uploadFileName))
mydb.commit()
Did = cur.lastrowid

# --- Save image to folder ---
if fi.filename:
    upload_dir = f"C:/xampp/htdocs/NGO/html/ltr/upload/donor/{Did}"
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, uploadFileName)
    with open(file_path, "wb") as f:
        f.write(fi.file.read())

print("""
<script>
alert("Donor added successfully!");
location.href="DonorMList.py";
</script>
""")
