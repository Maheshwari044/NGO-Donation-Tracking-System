#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, os, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
ProjectTitle = form.getvalue("ProjectTitle")
Description = form.getvalue("Description")
ProjectStatus = form.getvalue("ProjectStatus")
fi = form['ProjectImage']

# Get filename
ext = os.path.splitext(fi.filename)[1] if fi.filename else ".png"
uploadFileName = f"project{ext}"

# DB Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    use_pure=True
)
mycursor = mydb.cursor()

# Insert record with just the filename
query = """INSERT INTO projectmaster (ProjectTitle,Description, ProjectImage, ProjectStatus)
           VALUES (%s, %s, %s, %s)"""
mycursor.execute(query, (ProjectTitle,Description, uploadFileName, ProjectStatus))
mydb.commit()
pid = mycursor.lastrowid

# Folder path
upload_dir = f"C:/xampp/htdocs/NGO/html/ltr/upload/project/{pid}"
os.makedirs(upload_dir, exist_ok=True)

# Save image file
if fi.filename:
    file_path = os.path.join(upload_dir, uploadFileName)
    with open(file_path, 'wb') as f:
        f.write(fi.file.read())

print(f"""
<script>
alert("Project Added Successfully!");
location.href="ProjectMList.py";
</script>
""")
