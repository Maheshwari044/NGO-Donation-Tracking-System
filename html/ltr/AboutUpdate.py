#!C:/Python310/python.exe
import cgi, os, cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

import mysql.connector

form = cgi.FieldStorage()

id = form.getvalue("id")
h1 = form.getvalue("h1")
h2 = form.getvalue("h2")
h3 = form.getvalue("h3")
h4 = form.getvalue("h4")
d1 = form.getvalue("d1")
d2 = form.getvalue("d2")
d3 = form.getvalue("d3")
story = form.getvalue("story")
d4 = form.getvalue("d4")
mission = form.getvalue("mission")
d5 = form.getvalue("d5")

# ✅ PHYSICAL DIRECTORY PATH
UPLOAD_PATH = "C:/xampp/htdocs/NGO/html/ltr/upload/about/"

# Function to save image
def save_image(field, default):
    if field not in form:
        return default
    
    file = form[field]

    if file.filename:
        filename = os.path.basename(file.filename)
        filepath = os.path.join(UPLOAD_PATH, filename)

        # ✅ Save file safely
        with open(filepath, 'wb') as f:
            f.write(file.file.read())
        return filename

    return default

# Fetch old filenames
mydb = mysql.connector.connect(host="localhost", user="root", password="", database="ngo", ssl_disabled=True)
cur = mydb.cursor()
cur.execute("SELECT * FROM about WHERE id=%s", (id,))
old = cur.fetchone()

img1 = save_image("img1", old[2])
img2 = save_image("img2", old[3])
img3 = save_image("img3", old[4])
img4 = save_image("img4", old[13])
img5 = save_image("img5", old[14])

sql = """UPDATE about SET 
h1=%s, img1=%s, img2=%s, img3=%s, h2=%s, h3=%s, h4=%s, 
d1=%s, d2=%s, d3=%s, story=%s, d4=%s, 
img4=%s, img5=%s, mission=%s, d5=%s 
WHERE id=%s
"""


val = (h1, img1, img2, img3, h2, h3, h4, d1, d2, d3, story, d4, img4, img5, mission, d5, id)

cur.execute(sql, val)
mydb.commit()

print("""
<script>
alert("Record Updated Successfully!");
window.location.href="AboutList.py";
</script>
""")
