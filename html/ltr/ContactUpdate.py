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

# ---------- Get Form Data ----------
form = cgi.FieldStorage()

cid = form.getvalue("id")
para = form.getvalue("para") or ""
footerpara = form.getvalue("footerpara") or ""
address = form.getvalue("address") or ""
email = form.getvalue("email") or ""
telephoneno = form.getvalue("telephoneno") or ""
mapurl = form.getvalue("map") or ""

if not cid:
    print("<script>alert('❌ Invalid Contact ID!'); window.location.href='contactlist.py';</script>")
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

# ---------- Update Query ----------
query = """UPDATE contact 
           SET para=%s, footerpara=%s, address=%s, email=%s, telephoneno=%s, map=%s
           WHERE id=%s"""
values = (para, footerpara, address, email, telephoneno, mapurl, cid)

try:
    mycursor.execute(query, values)
    mydb.commit()
    print(f"""
    <script>
        alert("✅ Contact updated successfully!");
        window.location.href = "ContactList.py";
    </script>
    """)
except Exception as e:
    mydb.rollback()
    error_msg = str(e)
    print(f"""
    <script>
        alert("❌ Failed to update contact!\\n{error_msg}");
        window.location.href = "ContactList.py?cid={cid}";
    </script>
    """)

import footer