#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, os, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
pid = form.getvalue("pid")
ProjectTitle = form.getvalue("ProjectTitle")
Description = form.getvalue("Description")
ProjectStatus = form.getvalue("ProjectStatus")
fi = form["ProjectImage"]

# --- DB Connection ---
mydb = mysql.connector.connect(
    host="localhost", user="root", password="", database="ngo", use_pure=True
)
cur = mydb.cursor()

# --- Fetch old image filename ---
cur.execute("SELECT ProjectImage FROM projectmaster WHERE id=%s", (pid,))
row = cur.fetchone()
old_image = row[0] if row and row[0] else ""

# --- Prepare upload folder ---
upload_dir = f"C:/xampp/htdocs/NGO/html/ltr/upload/project/{pid}"
os.makedirs(upload_dir, exist_ok=True)

# --- Handle new image ---
if fi.filename:
    # Delete old image file if exists
    if old_image:
        old_file_path = os.path.join(upload_dir, old_image)
        if os.path.exists(old_file_path):
            os.remove(old_file_path)

    # Save new image
    ext = os.path.splitext(fi.filename)[1]
    filename = f"project{ext}"
    file_path = os.path.join(upload_dir, filename)
    with open(file_path, "wb") as f:
        f.write(fi.file.read())

    # Update DB with new filename
    query = """UPDATE projectmaster 
               SET ProjectTitle=%s, Description=%s, ProjectImage=%s, ProjectStatus=%s 
               WHERE id=%s"""
    cur.execute(query, (ProjectTitle, Description, filename, ProjectStatus, pid))
else:
    # No new image uploaded, keep old filename
    query = """UPDATE projectmaster 
               SET ProjectTitle=%s,Description=%s, ProjectStatus=%s 
               WHERE id=%s"""
    cur.execute(query, (ProjectTitle, Description, ProjectStatus, pid))

mydb.commit()

# --- Redirect with alert ---
print("""
<script>
alert('Project Updated Successfully!');
location.href='ProjectMList.py';
</script>
""")
