#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys, cgi, cgitb, mysql.connector, hashlib
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

# print("Content-Type:text/html; charset=utf-8\n")

import header

# --- Get User ID ---
form = cgi.FieldStorage()
uid = form.getvalue("uid")

if not uid:
    print("""
    <div class='container text-center mt-5'>
        <div class='alert alert-warning'>Please login first.</div>
    </div>
    """)
    
    exit()

# --- Handle Form Submission ---
if form.getvalue("submit"):
    old_pass = form.getvalue("old_password")
    new_pass = form.getvalue("new_password")
    confirm_pass = form.getvalue("confirm_password")

    if not old_pass or not new_pass or not confirm_pass:
        print("<div class='alert alert-danger text-center mt-3'>All fields are required!</div>")
    elif new_pass != confirm_pass:
        print("<div class='alert alert-danger text-center mt-3'>New passwords do not match!</div>")
    else:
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

            if not user:
                print("<div class='alert alert-danger text-center mt-3'>User not found!</div>")
            elif user["Password"] != old_pass:
                print("<div class='alert alert-danger text-center mt-3'>Incorrect old password!</div>")
            else:
                cursor.execute("UPDATE registration SET Password=%s WHERE id=%s", (new_pass, uid))
                mydb.commit()
                print("""
                <div class='alert alert-success text-center mt-3'>
                    Password updated successfully!
                    <a href='Profile.py?uid={}' class='btn btn-success btn-sm ms-2'>Back to Profile</a>
                </div>
                """.format(uid))
            cursor.close()
            mydb.close()
        except Exception as e:
            print(f"<div class='alert alert-danger text-center mt-3'>Database Error: {e}</div>")

# --- HTML Form ---
print(f"""
<div class="container py-5">
  <div class="row justify-content-center">
    <div class="col-md-6">
      <div class="card shadow-lg border-0 rounded-4">
        <div class="card-body">
          <h3 class="text-center text-primary fw-bold mb-4">Change Password</h3>

          <form method="POST" action="ChangePasswordBackend.py?uid={uid}">
            <div class="mb-3">
              <label class="form-label text-primary fw-semibold">Old Password</label>
              <input type="password" class="form-control" name="old_password" required>
            </div>
            <div class="mb-3">
              <label class="form-label text-primary fw-semibold">New Password</label>
              <input type="password" class="form-control" name="new_password" required minlength="6">
            </div>
            <div class="mb-4">
              <label class="form-label text-primary fw-semibold">Confirm New Password</label>
              <input type="password" class="form-control" name="confirm_password" required minlength="6">
            </div>
            <div class="d-grid gap-2">
              <button type="submit" name="submit" class="btn btn-primary btn-lg shadow">
                <i class="fa fa-save me-2"></i>Update Password
              </button>
              <a href="Profile.py?uid={uid}" class="btn btn-outline-secondary btn-lg shadow">
                <i class="fa fa-arrow-left me-2"></i>Back to Profile
              </a>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</div>

<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
""")


