#!C:/Python310/python.exe
import cgi, cgitb, os, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
sid = form.getvalue("id")
status = form.getvalue("status")

upload_dir = "C:/xampp/htdocs/NGO/html/ltr/upload/slider/"

# ✅ Connect to database
mydb = mysql.connector.connect(
    host="localhost", user="root", password="", database="ngo", ssl_disabled=True
)
cur = mydb.cursor()

# ✅ Safely handle file upload
fileitem = form["image"] if "image" in form else None
filename = None

if fileitem is not None and fileitem.filename:
    # New image uploaded
    filename = os.path.basename(fileitem.filename)
    filepath = os.path.join(upload_dir, filename)

    # Save new image
    with open(filepath, "wb") as f:
        f.write(fileitem.file.read())

    # Remove old image if exists
    cur.execute("SELECT Image FROM slider WHERE id=%s", (sid,))
    old = cur.fetchone()
    if old and old[0]:
        old_path = os.path.join(upload_dir, old[0])
        if os.path.exists(old_path):
            try:
                os.remove(old_path)
            except:
                pass

    # Update new image + status
    cur.execute("UPDATE slider SET Image=%s, Status=%s WHERE id=%s", (filename, status, sid))
else:
    # Only update status
    cur.execute("UPDATE slider SET Status=%s WHERE id=%s", (status, sid))

# ✅ Commit changes
mydb.commit()

print("<script>alert('✅ Slider updated successfully!');window.location.href='SliderList.py';</script>")
