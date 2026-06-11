#!C:/Python310/python.exe
import cgi, cgitb, mysql.connector, os
cgitb.enable()
print("Content-Type:text/html\n")

import header

form = cgi.FieldStorage()
sid = form.getvalue("id")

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

upload_dir = "C:/xampp/htdocs/NGO/html/ltr/upload/slider/"

if form.getvalue("update"):
    title = form.getvalue("title")
    desc = form.getvalue("desc")
    fileitem = form["image"] if "image" in form else None

    if fileitem and fileitem.filename:
        filename = os.path.basename(fileitem.filename)
        filepath = os.path.join(upload_dir, filename)
        open(filepath, "wb").write(fileitem.file.read())
        sql = "UPDATE slider SET Title=%s, Description=%s, Image=%s WHERE id=%s"
        mycursor.execute(sql, (title, desc, filename, sid))
    else:
        sql = "UPDATE slider SET Title=%s, Description=%s WHERE id=%s"
        mycursor.execute(sql, (title, desc, sid))
    mydb.commit()
    print("<script>alert('Slider updated successfully!');window.location.href='SliderList.py';</script>")

mycursor.execute("SELECT * FROM slider WHERE id=%s", (sid,))
data = mycursor.fetchone()

print(f"""
<div class="container mt-5">
  <h2 class="mb-4 text-center text-primary">Edit Slider</h2>
  <form method="post" enctype="multipart/form-data" class="p-4 border rounded shadow-sm" style="max-width:600px;margin:auto;">
    <div class="mb-3">
      <label class="form-label fw-bold">Title</label>
      <input type="text" name="title" class="form-control" value="{data[2]}" required>
    </div>
    <div class="mb-3">
      <label class="form-label fw-bold">Description</label>
      <textarea name="desc" class="form-control" rows="3">{data[3]}</textarea>
    </div>
    <div class="mb-3">
      <label class="form-label fw-bold">Image</label><br>
      <img src='/NgoDonationTracking/html/ltr/upload/slider/{data[1]}' width='200' height='100' class='mb-2'>
      <input type="file" name="image" class="form-control">
    </div>
    <button type="submit" name="update" class="btn btn-primary w-100">Update Slider</button>
  </form>
</div>
""")

import footer
