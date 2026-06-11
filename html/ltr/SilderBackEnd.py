#!C:/Python310/python.exe
import cgi, cgitb, os, mysql.connector
from pathlib import Path
cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
fileitem = form['Image']
status = form.getvalue('Status', 'Active')

if fileitem.filename:
    filename = os.path.basename(fileitem.filename)
    upload_dir = Path("C:/xampp/htdocs/NGO/html/ltr/upload/slider")
    upload_dir.mkdir(parents=True, exist_ok=True)
    filepath = upload_dir / filename
    with open(filepath, 'wb') as f:
        f.write(fileitem.file.read())
else:
    filename = "default.jpg"

mydb = mysql.connector.connect(
    host="localhost", user="root", password="", database="ngo", ssl_disabled=True
)
cur = mydb.cursor()

cur.execute("INSERT INTO slider (Image, Status) VALUES (%s, %s)", (filename, status))
mydb.commit()

print("""
<script>
alert('Slider Image Added Successfully!');
location.href='SliderList.py';
</script>
""")
