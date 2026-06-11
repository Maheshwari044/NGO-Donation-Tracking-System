#!C:/Python310/python.exe
import cgi, cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

import mysql.connector
import header

form = cgi.FieldStorage()
id = form.getvalue("id")

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo"
)

cur = mydb.cursor()
cur.execute("SELECT * FROM about WHERE id=%s", (id,))
data = cur.fetchone()
 
 

# Column index mapping
# 0 - id
# 1 - H1
# 2 - img1
# 3 - img2
# 4 - img3
# 5 - H2
# 6 - H3
# 7 - H4
# 8 - desc1
# 9 - desc2
# 10 - desc3
# 11 - story
# 12 - desc4
# 13 - img4
# 14 - img5
# 15 - mission
# 16 - desc5

print(f"""
<div class="page-wrapper" style="margin-left:230px;">
<div class="container-fluid">
<form action="AboutUpdate.py" method="POST" enctype="multipart/form-data">

<input type="hidden" name="id" value="{data[0]}">

<h3>Edit About Section</h3><br>

<label>Heading 1:</label>
<input type="text" name="h1" value="{data[1]}" class="form-control"><br>

<label>Image 1:</label><br>
<img src="/NGO/html/ltr/upload/about/{data[2]}" width="100"><br>
<input type="file" name="img1"><br><br>

<label>Image 2:</label><br>
<img src="/NGO/html/ltr/upload/about/{data[3]}" width="100"><br>
<input type="file" name="img2"><br><br>

<label>Image 3:</label><br>
<img src="/NGO/html/ltr/upload/about/{data[4]}" width="100"><br>
<input type="file" name="img3"><br><br>

<label>Heading 2:</label>
<input type="text" name="h2" value="{data[5]}" class="form-control"><br>

<label>Heading 3:</label>
<input type="text" name="h3" value="{data[6]}" class="form-control"><br>

<label>Heading 4:</label>
<input type="text" name="h4" value="{data[7]}" class="form-control"><br>

<label>Description 1:</label>
<textarea name="d1" class="form-control">{data[8]}</textarea><br>

<label>Description 2:</label>
<textarea name="d2" class="form-control">{data[9]}</textarea><br>

<label>Description 3:</label>
<textarea name="d3" class="form-control">{data[10]}</textarea><br>

<label>Our Story:</label>
<textarea name="story" class="form-control">{data[11]}</textarea><br>

<label>Description 4:</label>
<textarea name="d4" class="form-control">{data[12]}</textarea><br>

<label>Image 4:</label><br>
<img src="/NGO/html/ltr/upload/about/{data[13]}" width="100"><br>
<input type="file" name="img4"><br><br>

<label>Image 5:</label><br>
<img src="/NGO/html/ltr/upload/about/{data[14]}" width="100"><br>
<input type="file" name="img5"><br><br>

<label>Mission:</label>
<input type="text" name="mission" class="form-control" value="{data[15]}"><br>

<label>Description 5:</label>
<textarea name="d5" class="form-control">{data[16]}</textarea><br>

<input type="submit" value="Update" style="padding:10px; background:green; color:#fff;">

</form>
</div>
</div>
""")
import footer