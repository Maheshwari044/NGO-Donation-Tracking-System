#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, os, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
pid = form.getvalue("pid")

# --- DB connection ---
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    use_pure=True
)
cur = mydb.cursor()
cur.execute("SELECT * FROM donormaster WHERE id=%s", (pid,))
row = cur.fetchone()

if row:
    Did, DonorName, Email, PhoneNo, Password, Address, DateofBirth, img_file = row

    # --- Build web path for image ---
    server_img_path = f"C:/xampp/htdocs/NGO/html/ltr/upload/donor/{Did}/{img_file}" if img_file else ""
    if img_file and os.path.exists(server_img_path):
        web_img_path = f"/NGO/html/ltr/upload/donor/{Did}/{img_file}"
    else:
        web_img_path = "/NGO/html/ltr/upload/default.png"

    # --- Print form ---
    print(f"""
    <!DOCTYPE html>
    <html lang='en'>
    <head>
    <meta charset='UTF-8'>
    <title>Edit Donor</title>
    </head>
    <body style="font-family:Poppins, sans-serif; background:linear-gradient(135deg,#e3f2fd,#fce4ec);">

    <div style="width:70%; margin:40px auto; background:#fff; padding:40px 60px; border-radius:15px; box-shadow:0 6px 20px rgba(0,0,0,0.15);">
      <h1 style="text-align:center; color:#1976d2;">Edit Donor</h1>

      <form action="DonorMUpdate.py" method="post" enctype="multipart/form-data">
        <input type="hidden" name="Did" value="{Did}">

        <label>Sr No</label>
        <input type="text" name="SrNo" value="{Did}" readonly style="width:100%; padding:10px; background:#f5f5f5; color:#555;"><br><br>

        <label>Donor Name</label>
        <input type="text" name="DonorName" value="{DonorName}" style="width:100%; padding:10px;"><br><br>

        <label>Email</label>
        <input type="email" name="Email" value="{Email}" style="width:100%; padding:10px;"><br><br>

        <label>Phone No</label>
        <input type="text" name="PhoneNo" value="{PhoneNo}" style="width:100%; padding:10px;"><br><br>

        <label>Password</label>
        <input type="text" name="Password" value="{Password}" style="width:100%; padding:10px;"><br><br>

        <label>Address</label>
        <textarea name="Address" style="width:100%; padding:10px;">{Address}</textarea><br><br>

        <label>Date of Birth</label>
        <input type="date" name="DateofBirth" value="{DateofBirth}" style="width:100%; padding:10px;"><br><br>

        <label>Profile Picture</label><br>
        <img src="{web_img_path}" style="width:120px; border-radius:8px; margin-bottom:10px;"><br>
        <input type="file" name="ProfilePicture"><br><br>

        <input type="hidden" name="oldphoto" value="{img_file}">

        <button type="submit" style="background:#1976d2; color:white; padding:12px 25px; border:none; border-radius:8px; cursor:pointer;">
            Update Donor
        </button>
      </form>
    </div>
    </body>
    </html>
    """)
else:
    print("<h3 style='color:red; text-align:center;'>Donor not found!</h3>")

import footer
