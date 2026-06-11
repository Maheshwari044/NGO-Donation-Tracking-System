#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
import os
import sys

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html\n")

# Database connection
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

# Upload path
upload_dir = "C:/xampp/htdocs/NGO/html/ltr/upload/SpecialDonation/"

# Get form data
form = cgi.FieldStorage()
DonationTitle = form.getvalue("DonationTitle")
Description = form.getvalue("Description")
Requirement = form.getvalue("Requirement")
Status = form.getvalue("Status")
fileitem = form['Image']

# Validate form data
if not (DonationTitle and Description and Requirement and Status and fileitem.filename):
    print("""
    <html><body>
    <div class='container text-center mt-5'>
        <h3 style='color:red;'>❌ All fields are required!</h3>
        <a href='SpecialDonation.py' class='btn btn-primary mt-3'>Go Back</a>
    </div>
    </body></html>
    """)
    sys.exit()

# Save uploaded image
uploadFileName = os.path.basename(fileitem.filename)
open(os.path.join(upload_dir, uploadFileName), 'wb').write(fileitem.file.read())

# Insert into database
query = """
INSERT INTO specialdonation (DonationTitle, Description, Requirement, Status, Image)
VALUES (%s, %s, %s, %s, %s)
"""
values = (DonationTitle, Description, Requirement, Status, uploadFileName)

try:
    mycursor.execute(query, values)
    mydb.commit()
    print(f"""
    <html><body>
    <div class='container text-center mt-5'>
        <h3 style='color:green;'>✅ Special Donation Added Successfully!</h3>
        <a href='SpecialDonationList.py' class='btn btn-success mt-3'>View List</a>
    </div>
    </body></html>
    """)
except mysql.connector.Error as err:
    print(f"""
    <html><body>
    <div class='container text-center mt-5'>
        <h3 style='color:red;'>❌ Error: {err}</h3>
        <a href='SpecialDonation.py' class='btn btn-primary mt-3'>Try Again</a>
    </div>
    </body></html>
    """)

mycursor.close()
mydb.close()
