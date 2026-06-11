#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
from datetime import datetime
from decimal import Decimal

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

print("Content-Type:text/html\n")

import header

form = cgi.FieldStorage()
donation_id = form.getvalue("id")
uid = form.getvalue("uid")
PaidAmount = form.getvalue("PaidAmount")

# ✅ Validation
if not (donation_id and uid and PaidAmount):
    print("<script>alert('Invalid Request! Missing Required Fields.'); window.history.back();</script>")
    sys.exit()

try:
    PaidAmount = float(PaidAmount)
except:
    print("<script>alert('Invalid donation amount entered!'); window.history.back();</script>")
    sys.exit()

try:
    # ✅ Database Connection
    mydb = mysql.connector.connect(
        host="localhost",
        port="3306",
        user="root",
        password="",
        database="ngo",
        ssl_disabled=True
    )
    cur = mydb.cursor()

    # ✅ Fetch donation info
    cur.execute("SELECT DonationTitle, Price FROM specialdonation WHERE id=%s", (donation_id,))
    donation = cur.fetchone()

    if not donation:
        print("<script>alert('Donation record not found!'); window.history.back();</script>")
        sys.exit()

    DonationName = donation[0]
    Price = float(donation[1]) if isinstance(donation[1], Decimal) else float(donation[1])

    # ✅ Fetch user info from registration
    cur.execute("SELECT FullName, PhoneNumber, Email, Address FROM registration WHERE id=%s", (uid,))
    user = cur.fetchone()

    if user:
        FullName, PhoneNumber, Email, Address = user
    else:
        FullName, PhoneNumber, Email, Address = ("Unknown", "", "", "")

    # ✅ Overpayment check
    if PaidAmount > Price:
        print(f"""
            <script>
                alert("You cannot donate more than the target amount!\\nTarget: ₹{Price:.2f}");
                window.history.back();
            </script>
        """)
        sys.exit()

    # ✅ Calculate Remaining
    Remaining = Price - PaidAmount
    if Remaining < 0:
        Remaining = 0.0

    # ✅ Update specialdonation table
    status = "Completed" if Remaining == 0 else "Ongoing"
    cur.execute("UPDATE specialdonation SET Price=%s, Status=%s WHERE id=%s", (Remaining, status, donation_id))
    mydb.commit()

    # ✅ Insert into specialdonation_payment
    cur.execute("""
        INSERT INTO specialdonation_payment 
        (DonationID, DonationName, uid, FullName, PhoneNumber, Email, Address, Price, PaidAmount, Date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
    """, (donation_id, DonationName, uid, FullName, PhoneNumber, Email, Address, Price, PaidAmount))
    mydb.commit()

    # ✅ Success popup
    msg = f"Donation Successful! Paid: ₹{PaidAmount:.2f}, Remaining: ₹{Remaining:.2f}"
    print(f"""
        <script>
            alert("{msg}");
            window.location.href='SpecialDonationDetails.py?id={donation_id}&uid={uid}';
        </script>
    """)

except Exception as e:
    print(f"<p style='color:red;'>Error: {e}</p>")

finally:
    cur.close()
    mydb.close()
