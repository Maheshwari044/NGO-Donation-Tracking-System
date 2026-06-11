#!C:/Python310/python.exe
import sys, mysql.connector, cgitb
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

import header  # ✅ include header.py

print("""
<div class="container mt-5 pt-5">  <!-- top margin आणि padding -->
  <h3 class="text-center text-primary mb-4">🎂 Today's Birthday Donors 🎉</h3>
""")

# --- Database Connection ---
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo"
)
cursor = mydb.cursor(dictionary=True)

cursor.execute("SELECT * FROM registration WHERE DATE_FORMAT(dob, '%m-%d') = DATE_FORMAT(CURDATE(), '%m-%d')")
users = cursor.fetchall()

if not users:
    print("<div class='alert alert-info text-center'>No birthdays today 🎈</div>")
else:
    print("""
    <div class="table-responsive">
      <table class='table table-bordered table-striped shadow-sm align-middle'>
        <thead class='table-primary text-center'>
          <tr>
            <th>#</th>
            <th>Full Name</th>
            <th>Email</th>
            <th>Phone</th>
            <th>Action</th>
          </tr>
        </thead>
        <tbody>
    """)
    for i, user in enumerate(users, start=1):
        print(f"""
        <tr>
          <td class='text-center'>{i}</td>
          <td>{user['FullName']}</td>
          <td>{user['Email']}</td>
          <td>{user['PhoneNumber']}</td>
          <td class='text-center'>
            <a href='SendBirthdayRequest.py?email={user['Email']}&name={user['FullName']}' class='btn btn-success btn-sm'>
              Send Request 💌
            </a>
          </td>
        </tr>
        """)
    print("""
        </tbody>
      </table>
    </div>
    """)

print("</div>")

import footer  # ✅ close page layout
