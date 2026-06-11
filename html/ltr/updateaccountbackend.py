#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb
import mysql.connector
import os
import sys
import json
import time

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

print("Content-Type: text/html; charset=utf-8\n")

# ---------------- Helper: alert and redirect ----------------
def js_alert_and_redirect(msg, goto=None):
    jmsg = json.dumps(str(msg))
    if goto:
        gj = json.dumps(goto)
        print(f"""
            <html><body><script>
              alert({jmsg});
              window.location.href = {gj};
            </script></body></html>
        """)
    else:
        print(f"""
            <html><body><script>
              alert({jmsg});
              history.back();
            </script></body></html>
        """)
    sys.exit(0)

# -------------------- Read form --------------------
form = cgi.FieldStorage()
uid = form.getvalue("uid")
FullName = form.getvalue("FullName") or ""
Email = form.getvalue("Email") or ""
Password = form.getvalue("Password") or ""
PhoneNo = form.getvalue("PhoneNo") or ""
oldphoto = form.getvalue("oldphoto") or ""

if not uid:
    js_alert_and_redirect("UID missing. Cannot update account.", "index.py")

uid_str = str(uid)

# -------------------- File Upload --------------------
MAX_BYTES = 20 * 1024 * 1024  # 20 MB max
photo_filename = None

try:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    upload_dir = os.path.join(base_dir, "upload", "adminphoto", uid_str)
    os.makedirs(upload_dir, exist_ok=True)

    if 'Photo' in form and getattr(form['Photo'], 'filename', None):
        photoitem = form['Photo']
        raw_bytes = photoitem.file.read()
        if len(raw_bytes) > MAX_BYTES:
            js_alert_and_redirect(f"File too large. Max allowed: {MAX_BYTES} bytes.")

        _, ext = os.path.splitext(photoitem.filename)
        ext = ext.lower() if ext else ".jpg"
        photo_filename = f"abc{ext}"
        new_photo_path = os.path.join(upload_dir, photo_filename)

        # Remove existing files
        for f in os.listdir(upload_dir):
            fpath = os.path.join(upload_dir, f)
            if os.path.isfile(fpath):
                os.remove(fpath)

        with open(new_photo_path, 'wb') as out_f:
            out_f.write(raw_bytes)
    else:
        photo_filename = oldphoto

except Exception as e:
    js_alert_and_redirect(f"File upload error: {e}")

# -------------------- Update DB --------------------
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo",
        port=3306,
        ssl_disabled=True
    )
    cursor = mydb.cursor()

    cursor.execute("""
        UPDATE admin_login
        SET   FullName=%s, Email=%s, Password=%s, PhoneNo=%s, Photo=%s
        WHERE id=%s
    """, (  FullName, Email, Password, PhoneNo, photo_filename, uid_str))

    mydb.commit()
    cursor.close()
    mydb.close()

except Exception as e:
    js_alert_and_redirect(f"Database error: {e}")

# -------------------- Update localStorage & redirect --------------------
ts = int(time.time())
set_photo_js = f"localStorage.setItem('Photo', {json.dumps(photo_filename)});" if photo_filename else ""

print(f"""
<html><body>
<script>
try {{
    localStorage.setItem('FullName', {json.dumps(FullName)});
    localStorage.setItem('id', {json.dumps(uid_str)});
    {set_photo_js}
}} catch(e) {{ console.warn('localStorage error', e); }}
alert('Account updated successfully!');
window.location.href = 'myaccount.py?uid=' + {json.dumps(uid_str)} + '&v=' + {ts};
</script>
</body></html>
""")