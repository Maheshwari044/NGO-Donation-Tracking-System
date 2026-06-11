#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
from datetime import datetime
from decimal import Decimal

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
campaign_id = form.getvalue("id")
uid = form.getvalue("uid")
PaidAmount = form.getvalue("PaidAmount")

if not (campaign_id and uid and PaidAmount):
    print("<script>alert('Invalid Request! Missing Required Fields.');window.location.href='index.py';</script>")
    sys.exit()

PaidAmount = float(PaidAmount)

try:
    mydb = mysql.connector.connect(
        host="localhost",
        port="3306",
        user="root",
        password="",
        database="ngo",
        ssl_disabled=True
    )
    cur = mydb.cursor()

    # Get campaign details
    cur.execute("SELECT Title, Price FROM campaign WHERE id=%s", (campaign_id,))
    campaign = cur.fetchone()
    if not campaign:
        print("<script>alert('Invalid Campaign.');window.location.href='index.py';</script>")
        sys.exit()

    CampaignName = campaign[0]
    Price = float(campaign[1]) if isinstance(campaign[1], Decimal) else float(campaign[1])

    # Get user details
    cur.execute("SELECT FullName, PhoneNumber, Email, Address FROM registration WHERE id=%s", (uid,))
    user = cur.fetchone()
    if user:
        FullName, PhoneNumber, Email, Address = user
    else:
        FullName, PhoneNumber, Email, Address = ("Unknown", "", "", "")

    # Calculate remaining and update
    Remaining = Price - PaidAmount
    if Remaining < 0:
        Remaining = 0.0

    status = "Completed" if Remaining == 0 else "Active"
    cur.execute("UPDATE campaign SET Price=%s, Status=%s WHERE id=%s", (Remaining, status, campaign_id))
    mydb.commit()

    # Insert payment record
    cur.execute("""
        INSERT INTO campaign_payment 
        (CampaignID, CampaignName, uid, FullName, Email, Address, Price, PaidAmount, PhoneNumber, Date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
    """, (campaign_id, CampaignName, uid, FullName, Email, Address, Price, PaidAmount, PhoneNumber))
    mydb.commit()

    print(f"""
    <html>
    <head><title>Payment Successful</title></head>
    <body style='font-family:Arial;text-align:center;background:#f8fff8;'>
        <h2 style='color:green;'>✅ Payment Successful!</h2>
        <p>Thank you, <b>{FullName}</b>, for donating ₹{PaidAmount:.2f}</p>
        <p>Campaign: <b>{CampaignName}</b></p>
        <a href='CampaignDetails.py?id={campaign_id}&uid={uid}' style='text-decoration:none;color:white;background:green;padding:10px 15px;border-radius:5px;'>Back to Campaign</a>
    </body>
    </html>
    """)

except Exception as e:
    print(f"<script>alert('Error: {e}');</script>")

finally:
    cur.close()
    mydb.close()
