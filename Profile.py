#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
import cgi, cgitb, mysql.connector
cgitb.enable()

# print("Content-Type:text/html; charset=utf-8\n")

import header

# --- Get User ID ---
form = cgi.FieldStorage()
uid = form.getvalue("uid")

# --- If user not logged in ---
if not uid:
    print("""
    <div class='container text-center mt-5'>
        <div class='alert alert-warning'>Please login to view your account.</div>
    </div>
    """)
    import footer
    exit()

# --- Connect to Database ---
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo"
    )
    cursor = mydb.cursor(dictionary=True)
    cursor.execute("SELECT * FROM registration WHERE id=%s", (uid,))
    user = cursor.fetchone()
    cursor.close()
    mydb.close()
except Exception as e:
    print(f"<p style='color:red;text-align:center;'>Database Error: {e}</p>")
    import footer
    exit()

if not user:
    print("<div class='alert alert-danger text-center mt-5'>User not found.</div>")
    import footer
    exit()

# --- Profile Image Path ---
profile_img = user.get("ProfileImage", "")
if not profile_img or profile_img.lower() == "null":
    profile_img = "html/ltr/upload/Profile/default.png"
else:
    profile_img = f"html/ltr/upload/Profile/{uid}/{profile_img}"

# --- HTML OUTPUT ---
print(f"""
<body style="font-family: Arial, sans-serif;">
<div class="container py-5">
  <div class="row justify-content-center">
    <div class="col-lg-8">
      <div class="card shadow-lg border-0 rounded-4">
        <div class="card-body">
          <h2 class="card-title text-center mb-4 text-primary fw-bold">My Profile</h2>

          <!-- Profile Image -->
          <div class="text-center mb-4 position-relative" style="width:150px; margin:auto;">
            <label for="profileImage" class="d-block">
              <img src="{profile_img}" id="profilePreview" 
                   class="rounded-circle border border-3 border-primary shadow-sm" 
                   width="150" height="150" style="object-fit:cover;">
              <div class="position-absolute bottom-0 end-0 bg-primary text-white rounded-circle 
                          d-flex align-items-center justify-content-center shadow"
                   style="width:40px; height:40px; cursor:pointer;">
                <i class="fa fa-camera"></i>
              </div>
            </label>
          </div>

          <!-- Profile Update Form -->
          <form action="ProfileBackend.py" method="POST" enctype="multipart/form-data">
            <input type="hidden" name="user_id" value="{uid}">
            <input type="file" name="profile_image" id="profileImage" accept="image/*" style="display:none;">

            <div class="row mb-3">
              <div class="col-md-6">
                <label class="form-label text-primary fw-semibold">Full Name</label>
                <input type="text" class="form-control" name="FullName" value="{user.get('FullName','')}" required>
              </div>
              <div class="col-md-6">
                <label class="form-label text-primary fw-semibold">Phone Number</label>
                <input type="text" class="form-control" name="PhoneNumber" 
                       value="{user.get('PhoneNumber','')}" readonly 
                       style="background-color:#f5f5f5; color:#555; cursor:not-allowed;">
              </div>
            </div>

            <div class="row mb-3">
              <div class="col-md-6">
                <label class="form-label text-primary fw-semibold">Email</label>
                <input type="email" class="form-control" name="Email" 
                       value="{user.get('Email','')}" readonly 
                       style="background-color:#f5f5f5; color:#555; cursor:not-allowed;">
              </div>
              <div class="col-md-6">
                <label class="form-label text-primary fw-semibold">Date of Birth</label>
                <input type="date" class="form-control" name="dob" value="{user.get('dob','')}">
              </div>
            </div>

            <div class="mb-3">
              <label class="form-label text-primary fw-semibold">Address</label>
              <input type="text" class="form-control" name="Address" value="{user.get('Address','')}">
            </div>

            <div class="d-grid gap-2">
              <button type="submit" class="btn btn-primary btn-lg shadow">Update Info</button>
              <a href="ChangePassword.py?uid={uid}" class="btn btn-outline-danger btn-lg shadow">
                <i class="fa fa-lock me-2"></i>Change Password
              </a>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</div>

<!-- JS Preview for Profile Image -->
<script>
const profileInput = document.getElementById('profileImage');
const profilePreview = document.getElementById('profilePreview');

profilePreview.addEventListener('click', function() {{
    profileInput.click();
}});

profileInput.addEventListener('change', function() {{
    const file = this.files[0];
    if(file) {{
        const reader = new FileReader();
        reader.onload = function(e) {{
            profilePreview.src = e.target.result;
        }}
        reader.readAsDataURL(file);
    }}
}});
</script>

<!-- Bootstrap + FontAwesome -->
<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
""")

import footer
