#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi, cgitb, mysql.connector, sys
from datetime import date
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
# print("Content-Type:text/html; charset=utf-8\n")

import header

# ---------------- DATABASE CONNECTION ----------------
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True
)
cur = mydb.cursor()

# ---------------- GET DONOR UID ----------------
form = cgi.FieldStorage()
uid = form.getvalue("uid")

# ✅ donor name registration table मधून घेणे
donor_name = "Donor"
if uid:
    cur.execute("""
        SELECT FullName 
        FROM registration 
        WHERE id = %s
    """, (uid,))
    donor_data = cur.fetchone()
    if donor_data:
        donor_name = donor_data[0]

# ---------------- FETCH DATA ----------------
cur.execute("SELECT id, ProjectTitle, Description, ProjectStatus FROM projectmaster")
projects = cur.fetchall()

cur.execute("SELECT ProjectID, PackageName, ItemName, Quantity, Price FROM packagemaster")
packages = cur.fetchall()

cur.execute("SELECT id, ProjectName, PaidAmount, Date FROM donation WHERE uid=%s ORDER BY id DESC", (uid,))
donations = cur.fetchall()

cur.execute("""
SELECT id, DonationTitle, Price, Status 
FROM specialdonation
ORDER BY 
    CASE 
        WHEN Status='Active' THEN 1
        WHEN Status='Pending' THEN 2
        WHEN Status='Completed' THEN 3
        ELSE 4
    END
""")
special_donations = cur.fetchall()

cur.execute("""
SELECT FullName, Email 
FROM registration 
WHERE DATE_FORMAT(dob, '%m-%d') = DATE_FORMAT(CURDATE(), '%m-%d')
""")
birthday_users = cur.fetchall()

# ---------------- HTML START ----------------
print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Donor Dashboard</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
</head>

<body style="font-family:Segoe UI, sans-serif; background:#f4f6f8; margin:0; color:#333;">

<div style="max-width:1200px; margin:auto; padding:20px;">

<!-- ✅ Welcome Message -->
<div style="background:white;margin-top:70px; border-radius:16px; padding:25px; text-align:center; box-shadow:0 3px 8px rgba(0,0,0,0.1); margin-bottom:30px;">
  <h2 style="color:#007bff;">Welcome, {donor_name}! 👋</h2>
  <p style="color:#555;">We truly appreciate your continuous support and generosity 💚</p>
</div>




<!-- ✅ Available Projects -->
<h3 style="font-size:22px; color:#d9534f; border-left:6px solid #2e8b57; padding-left:10px; margin-bottom:15px;">📂 Available Projects</h3>
<div style="display:flex; flex-wrap:wrap; gap:20px;">
""")

for proj in projects:
    proj_id, title, desc, status = proj
    proj_packages = [p for p in packages if p[0] == proj_id]

    pkg_html = "<p style='color:#888; font-size:14px;'>No packages available.</p>"
    if proj_packages:
        pkg_html = "<table style='width:100%; border-collapse:collapse; font-size:14px; margin-top:8px;'>"
        pkg_html += "<tr style='background:#36454F; color:white;'><th style='padding:8px;'>Package</th><th style='padding:8px;'>Item</th><th style='padding:8px;'>Qty</th><th style='padding:8px;'>Price</th></tr>"
        for p in proj_packages:
            pkg_html += f"<tr><td style='padding:6px; border:1px solid #ddd;'>{p[1]}</td><td style='padding:6px; border:1px solid #ddd;'>{p[2]}</td><td style='padding:6px; border:1px solid #ddd;'>{p[3]}</td><td style='padding:6px; border:1px solid #ddd;'>₹{p[4]}</td></tr>"
        pkg_html += "</table>"

    print(f"""
    <div style="background:white; border-radius:16px; box-shadow:0 3px 8px rgba(0,0,0,0.1); padding:20px; flex:1 1 350px; transition:0.3s;">
        <h4 style="color:#007bff; margin-bottom:8px;">{title}</h4>
        <p style="color:#555; font-size:14px;">{desc}</p>
        <p><b>Status:</b> <span style="color:{'green' if status=='Active' else 'gray'};">{status}</span></p>
        {pkg_html}
    </div>
    """)

print("</div>")

# ✅ Special Donation Campaigns
print("""
<div style="background:white; border-radius:16px; box-shadow:0 3px 8px rgba(0,0,0,0.1); padding:25px; margin-top:40px;">
<h3 style="color:#d9534f; border-bottom:2px solid #2e8b57; padding-bottom:8px;">🌟 Special Donation Campaigns</h3>
""")

if not special_donations:
    print("<div style='text-align:center; color:#888; padding:15px;'>No special campaigns right now 😔</div>")
else:
    print("""
    <div style="overflow-x:auto; margin-top:15px;">
    <table style="width:100%; border-collapse:collapse; background:white;">
    <tr style="background:#36454F; color:white;">
        <th style="padding:10px;">ID</th>
        <th style="padding:10px;">Campaign Name</th>
        <th style="padding:10px;">Amount (₹)</th>
        <th style="padding:10px;">Status</th>
        <th style="padding:10px;">Receipt</th>
    </tr>
    """)
    for i, sd in enumerate(special_donations, start=1):
        sid, title, amount, status = sd
        color = "#2e8b57" if status == "Active" else "#f39c12" if status == "Pending" else "#888"
        print(f"""
        <tr>
            <td style="padding:10px; border:1px solid #ddd;">{i}</td>
            <td style="padding:10px; border:1px solid #ddd;">{title}</td>
            <td style="padding:10px; border:1px solid #ddd;">₹{amount:.2f}</td>
            <td style="padding:10px; border:1px solid #ddd; color:{color}; font-weight:bold;">{status}</td>
            <td style="padding:10px; border:1px solid #ddd;"><a href='Receipt.py?id={sid}&uid={uid}' style='text-decoration:none; background:#007bff; color:white; padding:5px 10px; border-radius:6px;'>View</a></td>
        </tr>
        """)
    print("</table></div>")
print("</div>")

# ✅ Donation History
print("""
<div style="margin-top:40px;">
<h3 style="color:#d9534f; border-bottom:2px solid #2e8b57; padding-bottom:8px;">💰 My Donations</h3>
<div style="overflow-x:auto;">
<table style="width:100%; border-collapse:collapse; background:white; border-radius:12px; box-shadow:0 3px 8px rgba(0,0,0,0.1);">
<tr style="background:#36454F; color:white;">
<th style="padding:10px;">Project</th><th style="padding:10px;">Amount</th><th style="padding:10px;">Date</th><th style="padding:10px;">Receipt</th>
</tr>
""")

if donations:
    for d in donations:
        did, pname, amount, date_ = d
        print(f"""
        <tr>
        <td style="padding:10px; border:1px solid #ddd;">{pname}</td>
        <td style="padding:10px; border:1px solid #ddd;">₹{amount}</td>
        <td style="padding:10px; border:1px solid #ddd;">{date_}</td>
        <td style="padding:10px; border:1px solid #ddd;"><a href='Receipt.py?uid={did}' style='text-decoration:none; background:#007bff; color:white; padding:5px 10px; border-radius:6px;'>View</a></td>
        </tr>
        """)
else:
    print("<tr><td colspan='4' style='text-align:center; color:#888; padding:15px;'>No donations yet.</td></tr>")

print("</table></div></div>")

# ✅ Notifications
print("""
<div style="background:white; border-radius:16px; box-shadow:0 3px 8px rgba(0,0,0,0.1); padding:25px; margin-top:40px;">
<h3 style="color:#d9534f; border-bottom:2px solid #2e8b57; padding-bottom:8px;">🎉 Notifications</h3>
""")

if birthday_users:
    print(f"<div style='background:#eafaf1; border-left:6px solid #2ecc71; padding:10px 15px; border-radius:8px; margin-top:10px;'>🎂 <b>{len(birthday_users)}</b> user(s) have birthday today!</div>")
else:
    print("<p style='color:#777;'>No birthdays today 🎈</p>")

print("</div></div>")

# ✅ Footer
import footer

print("</body></html>")
mydb.close()
print("""
<!-- Bootstrap JS Bundle -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
""")