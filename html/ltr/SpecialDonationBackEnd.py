#!C:/Python310/python.exe
import sys, cgi, cgitb, os, mysql.connector
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()


# ✅ Handle image upload safely
fi = None
uploadFileName = 'default.jpg'

if 'Images' in form and form['Images'].filename:
    fi = form['Images']
    ext = os.path.splitext(fi.filename)[1]  # get extension
    uploadFileName = f"Donation{ext}"  # keep extension


DonationTitle = form.getvalue("DonationTitle")
Description = form.getvalue("Description")
Requirement = form.getvalue("Requirement")
Quantity = form.getvalue("Quantity")
Price = form.getvalue("Price")
Status = form.getvalue("Status")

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

query = f"""
INSERT INTO specialdonation (Images, DonationTitle, Description, Requirement, Quantity, Price, Status)
VALUES ('{uploadFileName}', '{DonationTitle}', '{Description}', '{Requirement}', '{Quantity}', '{Price}', '{Status}')
"""
mycursor.execute(query)
mydb.commit()
Donation_id = mycursor.lastrowid

# ✅ Save file to folder (only if uploaded)
if fi is not None:
    upload_dir = Path(f"C:/xampp/htdocs/NGO/html/ltr/upload/SpecialDonation/{Donation_id}")
    upload_dir.mkdir(parents=True, exist_ok=True)
    file_path = upload_dir / uploadFileName
    with open(file_path, 'wb') as f:
        f.write(fi.file.read())

print(f'''
<script>
    alert("✅ Special Donation Added Successfully!");
    location.href="SpecialDonationList.py";
</script>
''')
