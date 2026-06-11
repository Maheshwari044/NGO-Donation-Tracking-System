#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
from datetime import datetime
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
uid = form.getvalue("uid")
pid = form.getvalue("pid")
package_name = form.getvalue("package")
amount = form.getvalue("amount")
payment_id = form.getvalue("payment_id")

if not (uid and pid and package_name and amount and payment_id):
    print("Missing data!")
    sys.exit()

try:
    # ✅ Database connection
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo",
        ssl_disabled=True
    )
    cur = mydb.cursor(buffered=True)

    # ✅ Fetch package info
    cur.execute("SELECT id, Price FROM packagemaster WHERE PackageName=%s AND ProjectID=%s", (package_name, pid))
    pkg = cur.fetchone()

    if not pkg:
        print("Invalid package!")
        sys.exit()

    pkg_id, price = pkg
    pay = float(amount)
    price = float(price)
    remaining = price - pay
    if remaining < 0:
        remaining = 0

    # ✅ Determine status
    status = "Completed" if remaining == 0 else "Ongoing"

    # ✅ Update packagemaster
    cur.execute("UPDATE packagemaster SET Price=%s, Status=%s WHERE id=%s", (remaining, status, pkg_id))
    mydb.commit()

    # ✅ Fetch project info
    cur.execute("SELECT ProjectTitle FROM projectmaster WHERE id=%s", (pid,))
    project = cur.fetchone()
    project_name = project[0] if project else "Unknown Project"

    # ✅ Fetch user info
    cur.execute("SELECT FullName, PhoneNumber, Email, Address FROM registration WHERE id=%s", (uid,))
    user = cur.fetchone()
    full_name, phone, email, address = user if user else ("Unknown", "", "", "")

    # ✅ Insert into donation table
    cur.execute("""
        INSERT INTO donation (ProjectID, ProjectName, uid, FullName, PhoneNumber, Email, Address, Price, PaidAmount, Date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
    """, (pid, project_name, uid, full_name, phone, email, address, price, pay))
    mydb.commit()

    # ✅ Payment success message
    print(f"""
        <script>
            alert("Payment Successful! Paid Rs.{pay:.2f}\\nRemaining Rs.{remaining:.2f}");
            window.location.href = "ProjectDetails.py?uid={uid}&&pid={pid}";
        </script>
    """)

except Exception as e:
    print(f"<p style='color:red;'>Error: {e}</p>")
