#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgitb
cgitb.enable()
import sys
sys.stdout.reconfigure(encoding='utf-8')
import header
print("Content-Type: text/html; charset=utf-8\n")
import mysql.connector

# -------------------- Database Connection --------------------
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# -------------------- Stats --------------------
mycursor.execute("SELECT COUNT(*) AS total FROM projectmaster;")
total_projects = mycursor.fetchone()['total']

mycursor.execute("SELECT COUNT(*) AS total FROM donormaster;")
total_donors = mycursor.fetchone()['total']

mycursor.execute("SELECT SUM(PaidAmount) AS total FROM donation;")
total_donations = mycursor.fetchone()['total'] or 0

# -------------------- Recent Donations --------------------
mycursor.execute("""
    SELECT FullName, ProjectName, PaidAmount, Date 
    FROM donation 
    ORDER BY Date DESC, id DESC 
    LIMIT 5;
""")
recent_donations = mycursor.fetchall()

# -------------------- Special Campaigns --------------------
mycursor.execute("""
    SELECT Title, Status 
    FROM campaign
    WHERE Status IN ('Active', 'Completed', 'Ongoing');
""")
campaigns = mycursor.fetchall()

# -------------------- Donor Birthdays --------------------
mycursor.execute("""
    SELECT id, FullName, Email, PhoneNumber, dob 
    FROM registration 
    WHERE DATE_FORMAT(dob, '%m-%d') = DATE_FORMAT(CURDATE(), '%m-%d')
""")
birthday_donors = mycursor.fetchall()

# exec(open("checklogin.py").read())
# -------------------- HTML --------------------
print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Admin Dashboard</title>
<link href="https://cdn.jsdelivr.net/npm/remixicon@4.0.0/fonts/remixicon.css" rel="stylesheet">
<style>
@media (max-width: 768px) {{
  table thead {{ display:none; }}
  table, table tbody, table tr, table td {{
    display:block; width:100%;
  }}
  table tr {{
    margin-bottom:15px; border:1px solid #ddd; border-radius:12px;
    box-shadow:0 3px 6px rgba(0,0,0,0.05); padding:10px;
  }}
  table td {{
    text-align:right; padding:10px 15px; position:relative;
    font-size:14px; border-bottom:1px solid #f0f0f0;
  }}
  table td::before {{
    content:attr(data-label); position:absolute; left:15px; width:50%;
    text-align:left; font-weight:bold; color:#2e8b57;
  }}
  table td:last-child {{ border-bottom:none; }}
}}
</style>
</head>

<body style="font-family:'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin:0; background-color:#f4f6f8; color:#333;">



<div style="padding:20px; max-width:1200px; margin:auto;">

  <!-- ✅ Stats Section -->
  <div style="display:flex; margin-top:50px; flex-wrap:wrap; gap:25px; margin-bottom:40px; justify-content:center;">

    <div style="flex:1 1 260px; background:linear-gradient(135deg, #e3f2fd, #bbdefb); padding:25px; border-radius:16px;
                box-shadow:0 6px 14px rgba(0,0,0,0.1); text-align:center; transition:all 0.3s ease; cursor:pointer;"
         onmouseover="this.style.transform='translateY(-6px)';" 
         onmouseout="this.style.transform='translateY(0)';">
      <i class="ri-folder-2-fill" style="font-size:40px; color:#2962FF; margin-bottom:10px;"></i>
      <h3 style="margin:5px 0; font-size:18px;">Total Projects</h3>
      <p style="font-size:30px; font-weight:bold; color:#0d47a1;">{total_projects}</p>
    </div>

    <div style="flex:1 1 260px; background:linear-gradient(135deg, #fff3e0, #ffe0b2); padding:25px; border-radius:16px;
                box-shadow:0 6px 14px rgba(0,0,0,0.1); text-align:center; transition:all 0.3s ease; cursor:pointer;"
         onmouseover="this.style.transform='translateY(-6px)';"
         onmouseout="this.style.transform='translateY(0)';">
      <i class="ri-user-heart-fill" style="font-size:40px; color:#ff8f00; margin-bottom:10px;"></i>
      <h3 style="margin:5px 0; font-size:18px;">Total Donors</h3>
      <p style="font-size:30px; font-weight:bold; color:#e65100;">{total_donors}</p>
    </div>

    <div style="flex:1 1 260px; background:linear-gradient(135deg, #e8f5e9, #c8e6c9); padding:25px; border-radius:16px;
                box-shadow:0 6px 14px rgba(0,0,0,0.1); text-align:center; transition:all 0.3s ease; cursor:pointer;"
         onmouseover="this.style.transform='translateY(-6px)';"
         onmouseout="this.style.transform='translateY(0)';">
      <i class="ri-hand-coin-fill" style="font-size:40px; color:#2e7d32; margin-bottom:10px;"></i>
      <h3 style="margin:5px 0; font-size:18px;">Total Donations</h3>
      <p style="font-size:30px; font-weight:bold; color:#1b5e20;">₹{total_donations}</p>
    </div>

  </div>

  <!-- ✅ Recent Donations -->
  <div style="margin:40px auto; max-width:1100px; background:#fff; border-radius:16px;
              box-shadow:0 6px 16px rgba(0,0,0,0.1); padding:25px;">
    <h2 style="font-size:22px; margin-bottom:20px; color:#d9534f; border-left:6px solid #2e8b57;
               padding-left:10px; display:flex; align-items:center;">
      💌 Recent Donations
    </h2>

    <div style="overflow-x:auto;">
      <table style="width:100%; border-collapse:collapse; background-color:#fff; border-radius:12px;
                    overflow:hidden; box-shadow:0 3px 8px rgba(0,0,0,0.1); min-width:500px;">
        <thead>
          <tr style="background-color:#36454F; color:#fff;">
            <th style="padding:14px 16px;">Donor Name</th>
            <th style="padding:14px 16px;">Project</th>
            <th style="padding:14px 16px;">Amount</th>
            <th style="padding:14px 16px;">Date</th>
          </tr>
        </thead>
        <tbody>
""")

for donor in recent_donations:
    print(f"""
          <tr style="border-bottom:1px solid #eee;" 
              onmouseover="this.style.backgroundColor='#e8f5e9';"
              onmouseout="this.style.backgroundColor='white';">
            <td data-label='Donor Name' style='padding:12px 16px;'>{donor['FullName']}</td>
            <td data-label='Project' style='padding:12px 16px;'>{donor['ProjectName']}</td>
            <td data-label='Amount' style='padding:12px 16px; color:#007bff; font-weight:bold;'>₹{donor['PaidAmount']}</td>
            <td data-label='Date' style='padding:12px 16px;'>{donor['Date']}</td>
          </tr>
    """)

print("""
        </tbody>
      </table>
    </div>
  </div>
""")

# ✅ Special Campaigns (Modern + Responsive)
print("""
<div style="margin-bottom:30px; padding:15px; background:linear-gradient(135deg, #f8fff9, #e8f5e9); border-radius:16px; box-shadow:0 6px 14px rgba(0,0,0,0.1);">
  <h2 style="font-size:22px; margin-bottom:20px; color:#d9534f; border-left:5px solid #2e8b57; padding-left:10px; font-weight:600;">
    🌟 Special Donation Campaigns
  </h2>

  <div style="overflow-x:auto;">
    <table style="width:100%; border-collapse:collapse; background-color:#fff; border-radius:12px; overflow:hidden; 
                  box-shadow:0 3px 8px rgba(0,0,0,0.1); min-width:500px;">
      <tr style="background-color:#36454F; color:#fff;">
        <th style="padding:14px 16px;">Campaign Name</th>
        <th style="padding:14px 16px;">Status</th>
      </tr>
""")

if campaigns:
    for camp in campaigns:
        color = "#007bff" if camp['Status'].lower() in ["active", "ongoing"] else "#ff3d00"
        badge_bg = "#e8f5e9" if camp['Status'].lower() in ["active", "ongoing"] else "#ffebee"
        print(f"""
      <tr style="border-bottom:1px solid #eee;" onmouseover="this.style.backgroundColor='#f1f8e9';"
          onmouseout="this.style.backgroundColor='#fff';">
        <td style="padding:14px 16px; font-weight:500;">
          <i class='ri-megaphone-fill' style='color:#2e8b57; margin-right:8px;'></i>{camp['Title']}
        </td>
        <td style="padding:14px 16px;">
          <span style="background:{badge_bg}; color:{color}; padding:6px 12px; border-radius:25px; font-weight:bold; font-size:14px;">
            {camp['Status']}
          </span>
        </td>
      </tr>
""")
else:
    print("""
      <tr><td colspan='2' style='padding:16px; text-align:center; color:#888;'>No active or completed campaigns 🎯</td></tr>
""")

print("""
    </table>
  </div>
</div>
""")

# ✅ Donor Birthdays
print("""
<div style="margin-bottom:30px;">
<h2 style="font-size:20px; margin-bottom:15px; border-bottom:2px solid #2e8b57; display:inline-block; padding-bottom:5px;">
🎂 Donor Birthdays Today 🎉
</h2>
<div style="display:flex; flex-wrap:wrap; gap:15px; justify-content:center;">
""")

if not birthday_donors:
    print("""
    <div style="background-color:#fff; padding:20px; border-radius:12px; box-shadow:0 3px 8px rgba(0,0,0,0.1); text-align:center; width:100%;">
        <p style="color:#888; margin:0;">No birthdays today 🎈</p>
    </div>
    """)
else:
    for donor in birthday_donors:
        print(f"""
        <div style="background-color:#fff; padding:15px 20px; border-radius:12px; box-shadow:0 3px 8px rgba(0,0,0,0.1); min-width:220px; text-align:center;">
            <h4 style="margin:0 0 5px 0; font-size:16px; color:#777;">{donor['FullName']}</h4>
            <p style="margin:0; color:#555;">{donor['Email']}</p>
            <p style="margin:0; color:#777; font-size:13px;">📞 {donor['PhoneNumber']}</p>
            <a href='SendBirthdayRequest.py?email={donor['Email']}&name={donor['FullName']}' 
               style='display:inline-block; margin-top:8px; background-color:#007bff; color:#fff; padding:6px 10px; border-radius:6px; text-decoration:none; font-size:13px;'>
              Send Request 💌
            </a>
        </div>
        """)

print("""
</div></div>
</div>
</body>
</html>
""")

import footer
