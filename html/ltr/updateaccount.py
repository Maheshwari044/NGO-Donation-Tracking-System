#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, time
cgitb.enable()
import sys
sys.stdout.reconfigure(encoding='utf-8')

print("Content-Type:text/html; charset=utf-8\n")

# --------------------------
# UID from URL
# --------------------------
form = cgi.FieldStorage()
uid = form.getvalue("uid")

# --------------------------
# DB Connection
# --------------------------
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    port=3306,
    ssl_disabled=True
)
cursor = mydb.cursor(dictionary=True)

# --------------------------
# Fetch user data
# --------------------------
user = None
if uid:
    cursor.execute("SELECT * FROM admin_login WHERE id=%s", (uid,))
    user = cursor.fetchone()

# --------------------------
# Assign values for prefill
# --------------------------
if user: 
    FullName = user['FullName']
    Email = user['Email']
    Password = user.get('Password', '')
    PhoneNo = user['PhoneNo']
    Photo = user.get('Photo', '')
else:
    FullName = Email = PhoneNo = Password = Photo = ''

# --------------------------
# Profile photo path with cache bypass
# --------------------------
timestamp = int(time.time())
if Photo:
    photo_path = f"/NGO/html/ltr/upload/admin/{uid}/{Photo}?v={timestamp}"
else:
    photo_path = f"/NGO/html/ltr/upload/admin/default.jpg?v={timestamp}"

# --------------------------
# HTML Output
# --------------------------
print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>My Account</title>
</head>
<body style="margin:0; padding:0; font-family:'Segoe UI', sans-serif; background:linear-gradient(135deg,#2962ff,#64b5f6); min-height:100vh; display:flex; justify-content:center; align-items:center;">
<div style="background:#fff; border-radius:20px; box-shadow:0 4px 15px rgba(0,0,0,0.2); padding:30px; width:90%; max-width:500px; position:relative;">

    <!-- Back Button -->
    <a href="index.py"
       style="display:inline-block; text-decoration:none; text-align:center; background:#1976d2; color:#fff; font-weight:bold; border:none; border-radius:30px; padding:10px 20px; cursor:pointer; transition:0.3s; position:absolute; top:20px; left:20px;"
       onmouseover="this.style.background='#0d47a1';"
       onmouseout="this.style.background='#1976d2';">&#8592; Back</a>

    <h2 style="text-align:center; font-weight:bold; margin-bottom:30px; color:#2962ff;">My Account</h2>

    <form method="post" action="updateaccountbackend.py" enctype="multipart/form-data" style="display:flex; flex-direction:column;">
        <input type="hidden" name="uid" value="{uid}">

        <label style="margin-top:10px; font-weight:bold;">Full Name</label>
        <input type="text" name="FullName" value="{FullName}" style="width:100%; padding:10px; margin-top:5px; border-radius:10px; border:1px solid #ccc;">

        <label style="margin-top:10px; font-weight:bold;">Email</label>
        <input type="email" name="Email" value="{Email}" style="width:100%; padding:10px; margin-top:5px; border-radius:10px; border:1px solid #ccc;">

        <label style="margin-top:10px; font-weight:bold;">Phone</label>
        <input type="text" name="PhoneNo" value="{PhoneNo}" style="width:100%; padding:10px; margin-top:5px; border-radius:10px; border:1px solid #ccc;">

        <label style="margin-top:10px; font-weight:bold;">Current Photo</label>
        <div style="display:flex; flex-direction:column; align-items:center; margin:10px 0;">
            <img id="previewImg" src="{photo_path}" style="width:180px; border-radius:10px; margin-bottom:10px;">
            <input type="file" class="form-control" id="photo" name="Photo">
            <input type="hidden" name="oldphoto" value="{Photo}">    
        </div>

        <label style="margin-top:10px; font-weight:bold;">Password</label>
        <input type="password" name="Password" value="{Password}" style="width:100%; padding:10px; margin-top:5px; border-radius:10px; border:1px solid #ccc;">

        <div style="display:flex; justify-content:center; gap:20px; margin-top:20px;">
            <button type="submit"
                style="display:inline-block; text-decoration:none; text-align:center; background:#2962ff; color:#fff; font-weight:bold; border:none; border-radius:30px; padding:10px 25px; cursor:pointer; transition:0.3s;"
                onmouseover="this.style.background='#0039cb';"
                onmouseout="this.style.background='#2962ff';">
                Update Account
            </button>
        </div>
    </form>
</div>



</body>
</html>
""")
print("""

<script>
// Live preview before upload
document.getElementById('photo').addEventListener('change', function(event){
    const [file] = event.target.files;
    if(file){
        document.getElementById('previewImg').src = URL.createObjectURL(file);
    }
});
</script>

""")