#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()

UserName = form.getvalue("UserName")
ProjectName = form.getvalue("ProjectName")
PackageName = form.getvalue("PackageName")
Amount = form.getvalue("Amount")
PaymentStatus = form.getvalue("PaymentStatus")
PaymentMode = form.getvalue("PaymentMode")
PaymentDate = form.getvalue("PaymentDate")

# --- DB Connection ---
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

# --- Insert Query ---
query = """INSERT INTO donationmaster 
(UserName, ProjectName, PackageName, Amount, PaymentStatus, PaymentMode, PaymentDate)
VALUES (%s, %s, %s, %s, %s, %s, %s)"""
values = (UserName, ProjectName, PackageName, Amount, PaymentStatus, PaymentMode, PaymentDate)

mycursor.execute(query, values)
mydb.commit()

print("""
<script>
alert("Donation Added Successfully!");
location.href="DonationMList.py";
</script>
""")
