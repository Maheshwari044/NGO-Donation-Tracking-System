#!C:/Python310/python.exe
import sys, os, cgi, cgitb, mysql.connector
from pathlib import Path
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()

# ✅ Upload image
uploadFileName = 'default.jpg'
fi = None
if 'Images' in form and form['Images'].filename:
    fi = form['Images']
    ext = os.path.splitext(fi.filename)[1]
    uploadFileName = f"Campaign{ext}"

# ✅ Form fields
Title = form.getvalue("Title", "")
Description = form.getvalue("Description", "")
Date = form.getvalue("Date", "")
Requirement = form.getvalue("Requirement", "")
Quantity = form.getvalue("Quantity", "0")
Price = form.getvalue("Price", "0.00")
Status = form.getvalue("Status", "Pending")

# ✅ DB connect
mydb = mysql.connector.connect(
    host="localhost", port="3306",
    user="root", password="",
    database="ngo", ssl_disabled=True
)
mycursor = mydb.cursor()

query = """
INSERT INTO campaign (ImageName, Title, Description, `Date`, Requirement, Quantity, Price, Status)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""
mycursor.execute(query, (uploadFileName, Title, Description, Date, Requirement, Quantity, Price, Status))
mydb.commit()
Campaign_id = mycursor.lastrowid

# ✅ Save image
if fi is not None:
    ext = os.path.splitext(fi.filename)[1]
    uploadFileName = f"Campaign_{Campaign_id}{ext}"
    upload_dir = Path(f"C:/xampp/htdocs/NGO/html/ltr/upload/campaign/{Campaign_id}")
    upload_dir.mkdir(parents=True, exist_ok=True)
    file_path = upload_dir / uploadFileName
    with open(file_path, 'wb') as f:
        f.write(fi.file.read())

    # ✅ Update correct filename
    mycursor.execute("UPDATE campaign SET ImageName=%s WHERE id=%s", (uploadFileName, Campaign_id))
    mydb.commit()

print("""
<script>
alert("Campaign Added Successfully!");
location.href="SpecialCampaignList.py";
</script>
""")
