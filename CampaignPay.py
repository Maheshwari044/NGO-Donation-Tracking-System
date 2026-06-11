#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
from datetime import datetime
from decimal import Decimal

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

print("Content-Type:text/html\n")

import header

# ✅ Get form data
form = cgi.FieldStorage()
campaign_id = form.getvalue("id")
uid = form.getvalue("uid")
PaidAmount = form.getvalue("PaidAmount")

# ✅ Validation
if not (campaign_id and uid and PaidAmount):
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

    # ✅ Fetch campaign info
    cur.execute("SELECT Title, Price FROM campaign WHERE id=%s", (campaign_id,))
    campaign = cur.fetchone()

    if not campaign:
        print("<script>alert('Campaign not found!'); window.history.back();</script>")
        sys.exit()

    CampaignName = campaign[0]
    Price = float(campaign[1]) if isinstance(campaign[1], Decimal) else float(campaign[1])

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

    # ✅ Calculate remaining amount
    Remaining = Price - PaidAmount
    if Remaining < 0:
        Remaining = 0.0

    # ✅ Update campaign table (remaining price & status)
    status = "Completed" if Remaining == 0 else "Active"
    cur.execute("UPDATE campaign SET Price=%s, Status=%s WHERE id=%s", (Remaining, status, campaign_id))
    mydb.commit()

    # ✅ Insert into campaign_payment table
    cur.execute("""
        INSERT INTO campaign_payment 
        (CampaignID, CampaignName, uid, FullName, Email, Address, Price, PaidAmount, PhoneNumber, Date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
    """, (campaign_id, CampaignName, uid, FullName, Email, Address, Price, PaidAmount, PhoneNumber))
    mydb.commit()

    # ✅ Success popup
    msg = f"Donation Successful! Paid: ₹{PaidAmount:.2f}, Remaining: ₹{Remaining:.2f}"
    print(f"""
        <script>
            alert("{msg}");
            window.location.href='CampaignDetails.py?id={campaign_id}&uid={uid}';
        </script>
    """)

except Exception as e:
    print(f"<p style='color:red;'>Error: {e}</p>")

finally:
    cur.close()
    mydb.close()
