#!C:/Python310/python.exe
import cgi, cgitb, os, sys, mysql.connector
from pathlib import Path

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

print("Content-Type:text/html; charset=utf-8\n")

# ✅ Get form data
form = cgi.FieldStorage()

id = form.getvalue("id")
Title = form.getvalue("Title", "")
Description = form.getvalue("Description", "")
Date = form.getvalue("Date", "")
Requirement = form.getvalue("Requirement", "")
Quantity = form.getvalue("Quantity", "")
Price = form.getvalue("Price", "")
Status = form.getvalue("Status", "")
ReplaceImage = form.getvalue("ReplaceImage", "")

# ✅ Connect to MySQL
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

# ✅ Handle Image Upload
uploadFileName = ReplaceImage  # keep old image if not replaced
if 'Image' in form and form['Image'].filename:
    fi = form['Image']
    ext = os.path.splitext(fi.filename)[1]
    uploadFileName = f"Campaign{ext}"

    upload_dir = Path(f"C:/xampp/htdocs/NGO/html/ltr/upload/Campaign/{id}")
    upload_dir.mkdir(parents=True, exist_ok=True)
    file_path = upload_dir / uploadFileName

    # delete old image if exists
    old_path = upload_dir / ReplaceImage
    if old_path.exists():
        os.remove(old_path)

    with open(file_path, 'wb') as f:
        f.write(fi.file.read())

# ✅ Update Query
query = """
UPDATE campaign 
SET ImageName=%s, Title=%s, Description=%s, `Date`=%s, Requirement=%s, Quantity=%s, Price=%s, Status=%s
WHERE id=%s
"""
mycursor.execute(query, (uploadFileName, Title, Description, Date, Requirement, Quantity, Price, Status, id))
mydb.commit()

# ✅ Success message
print("""
<script>
    alert("Campaign Updated Successfully!");
    window.location.href="SpecialCampaignList.py";
</script>
""")
