#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, os, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
Did = form.getvalue("Did")
DonorName = form.getvalue("DonorName")
Email = form.getvalue("Email")
PhoneNo = form.getvalue("PhoneNo")
Password = form.getvalue("Password")
Address = form.getvalue("Address")
DateofBirth = form.getvalue("DateofBirth")
oldphoto = form.getvalue("oldphoto")
fi = form["ProfilePicture"] if "ProfilePicture" in form else None

# DB Connection
mydb = mysql.connector.connect(
    host="localhost", user="root", password="", database="ngo", use_pure=True
)
cur = mydb.cursor()

# --- Handle new image ---
# --- Safely get the file field ---


# --- Handle new image ---
if fi is not None and fi.filename:  # check that file exists and has a filename
    ext = os.path.splitext(fi.filename)[1]
    uploadFileName = "abc" + ext
    upload_dir = f"C:/xampp/htdocs/NGO/html/ltr/upload/donor/{Did}"
    os.makedirs(upload_dir, exist_ok=True)

    # Delete old file if exists
    if oldphoto:
        old_file_path = f"C:/xampp/htdocs/NGO/html/ltr/upload/donor/{Did}/{oldphoto}"
        if os.path.exists(old_file_path):
            os.remove(old_file_path)

    # Save new file
    file_path = os.path.join(upload_dir, uploadFileName)
    with open(file_path, "wb") as f:
        f.write(fi.file.read())

    # Store only filename in DB
    image_path = uploadFileName
else:
    image_path = oldphoto


# --- Update DB ---
query = """UPDATE donormaster SET
DonorName=%s, Email=%s, PhoneNo=%s, Password=%s,
Address=%s, DateofBirth=%s, ProfilePicture=%s
WHERE id=%s"""
cur.execute(query, (DonorName, Email, PhoneNo, Password, Address, DateofBirth, image_path, Did))
mydb.commit()

print("""
<script>
alert("Donor updated successfully!");
location.href="DonorMList.py";
</script>
""")
