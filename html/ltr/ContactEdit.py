#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

import header  # Common navbar + CSS

# ---------- Get Contact ID ----------
form = cgi.FieldStorage()
cid = form.getvalue("cid")

if not cid:
    print("<div class='alert alert-danger text-center mt-5'>❌ Invalid Contact ID.</div>")
    import footer
    sys.exit()

# ---------- Database Connection ----------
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

query = f"SELECT id, para, footerpara, address, email, telephoneno, map FROM contact WHERE id={cid}"
mycursor.execute(query)
myresult = mycursor.fetchone()

if not myresult:
    print("<div class='alert alert-warning text-center mt-5'>No contact record found!</div>")
    import footer
    sys.exit()

# ---------- Form Display ----------
cid, para, footerpara, address, email, telephoneno, mapurl = myresult

print(f"""
<div class="container py-5" style="margin-top:30px;">
    <div class="card shadow-lg border-0 mx-auto" style="max-width:700px;">
        <div class="card-header bg-primary text-white text-center fw-bold fs-5">
            Edit Contact Information
        </div>
        <div class="card-body bg-light">
            <form action="ContactUpdate.py" method="POST">

                <input type="hidden" name="id" value="{cid}">

                <div class="mb-3">
                    <label class="form-label fw-bold">Para</label>
                    <textarea name="para" class="form-control" rows="2">{para}</textarea>
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold">Footer Para</label>
                    <textarea name="footerpara" class="form-control" rows="2">{footerpara}</textarea>
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold">Address</label>
                    <input type="text" name="address" class="form-control" value="{address}">
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold">Email</label>
                    <input type="email" name="email" class="form-control" value="{email}">
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold">Telephone</label>
                    <input type="text" name="telephoneno" class="form-control" value="{telephoneno}">
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold">Map URL</label>
                    <input type="text" name="map" class="form-control" value="{mapurl}">
                </div>

                <div class="text-center mt-4">
                    <button type="submit" class="btn btn-success px-5 py-2">Update</button>
                    <a href="ContactList.py" class="btn btn-secondary px-4 py-2 ms-2">Back</a>
                </div>

            </form>
        </div>
    </div>
</div>

<style>
    body {{
        background-color: #f8f9fa;
    }}
    .card {{
        border-radius: 15px;
    }}
    textarea, input {{
        border-radius: 8px !important;
    }}
</style>
""")

import footer