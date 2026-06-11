#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, os, shutil, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
pid = form.getvalue("pid")

mydb = mysql.connector.connect(
    host="localhost", user="root", password="", database="ngo", use_pure=True
)
cur = mydb.cursor()

# Get image path
cur.execute("SELECT ProjectImage FROM projectmaster WHERE id=%s", (pid,))
data = cur.fetchone()
if data and data[0]:
    folder = f"C:/xampp/htdocs/NGO/html/ltr/upload/project/{pid}"
    if os.path.exists(folder):
        shutil.rmtree(folder)

cur.execute("DELETE FROM projectmaster WHERE id=%s", (pid,))
mydb.commit()

print("""
<script>
alert('Project Deleted Successfully!');
location.href='ProjectMList.py';
</script>
""")
