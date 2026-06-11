#!C:/Python310/python.exe
import cgitb, mysql.connector
cgitb.enable()
import sys
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")
import header

mydb = mysql.connector.connect(
    host="localhost", user="root", password="", database="ngo", ssl_disabled=True
)
cur = mydb.cursor()
cur.execute("SELECT id, Image, Status FROM slider ORDER BY id DESC")
rows = cur.fetchall()

print("""
<div class="page-wrapper">
  <div class="page-breadcrumb">
    <div class="row">
      <div class="col-5 align-self-center">
        <h4 class="page-title">Slider List</h4>
      </div>
    </div>
  </div>

  <div class="container-fluid">
    <table class="table table-bordered table-striped mt-4">
      <thead class="table-dark">
        <tr>
          <th>ID</th>
          <th>Image</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
""")

for row in rows:
    print(f"""
    <tr>
      <td>{row[0]}</td>
      <td><img src="/NGO/html/ltr/upload/slider/{row[1]}" width="150" height="80"></td>
      <td>{row[2]}</td>
    </tr>
    """)

print("""
      </tbody>
    </table>
  </div>
</div>
""")

import footer
