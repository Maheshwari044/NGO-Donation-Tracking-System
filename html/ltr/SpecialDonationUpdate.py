#!C:/Python310/python.exe
import cgi, cgitb, sys, mysql.connector, os
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

# --- Get Form Data ---
form = cgi.FieldStorage()
id = form.getvalue("id")
DonationTitle = form.getvalue("DonationTitle")
Description = form.getvalue("Description")
Requirement = form.getvalue("Requirement")
Quantity = form.getvalue("Quantity")
Price = form.getvalue("Price")
Status = form.getvalue("Status")
old_image = form.getvalue("ReplaceImage")

# --- Image Upload Handling ---
fi = None
uploadFileName = old_image  # default to old image

if 'Images' in form and form['Images'].filename:
    fi = form['Images']
    ext = os.path.splitext(fi.filename)[1]
    uploadFileName = f"Donation{ext}"  # use consistent name

# --- Database Connection ---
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

# --- Update Query ---
query = f"""
UPDATE specialdonation 
SET Images='{uploadFileName}', 
    DonationTitle='{DonationTitle}', 
    Description='{Description}', 
    Requirement='{Requirement}', 
    Quantity='{Quantity}', 
    Price='{Price}', 
    Status='{Status}'
WHERE id={id}
"""
mycursor.execute(query)
mydb.commit()

# --- Save new image if uploaded ---
if fi is not None:
    upload_dir = Path(f"C:/xampp/htdocs/NGO/html/ltr/upload/SpecialDonation/{id}")
    upload_dir.mkdir(parents=True, exist_ok=True)
    file_path = upload_dir / uploadFileName
    with open(file_path, 'wb') as f:
        f.write(fi.file.read())

print("""
<script>
    alert("✅ Special Donation Updated Successfully!");
    location.href="SpecialDonationList.py";
</script>
""")
