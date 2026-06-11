#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header

form = cgi.FieldStorage()
uid = form.getvalue("uid")

if not uid:
    print("<script>alert('Missing User ID! Please login again.'); window.location.href='Login.py';</script>")
    exit()

try:
    # --- Database Connection ---
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo"
    )
    cur = mydb.cursor()

    # --- Combined Donation Query ---
    query = f"""
        SELECT 'Project Donation' AS DonationType, id AS RefID, ProjectName AS Name, FullName, PhoneNumber, Email, Address, Price, PaidAmount, Date 
        FROM donation WHERE uid={uid}
        UNION ALL
        SELECT 'Special Donation' AS DonationType, id AS RefID, DonationName AS Name, FullName, PhoneNumber, Email, Address, Price, PaidAmount, Date 
        FROM specialdonation_payment WHERE uid={uid}
        UNION ALL
        SELECT 'Campaign Donation' AS DonationType, id AS RefID, CampaignName AS Name, FullName, PhoneNumber, Email, Address, Price, PaidAmount, Date 
        FROM campaign_payment WHERE uid={uid}
        ORDER BY Date DESC
    """
    cur.execute(query)
    all_donations = cur.fetchall()

    # --- HTML Start ---
    print("""
    <html>
    <head>
        <title>Donation History</title>
    </head>
    <body style="font-family:Arial, sans-serif; background:linear-gradient(120deg,#e3f2fd,#bbdefb); margin:0; padding:20px;">
        <h2 style="text-align:center; color:#0d47a1; margin-bottom:25px;">Your Donation History</h2>

        <div style="width:95%; margin:auto; background:white; padding:20px; border-radius:10px; box-shadow:0 4px 10px rgba(0,0,0,0.2); overflow-x:auto;">
            <table style="width:100%; border-collapse:collapse; font-size:14px;">
                <thead>
                    <tr style="background-color:#1976d2; color:white;">
                        <th style="padding:10px; border:1px solid #ddd;">Sr.No</th>
                        <th style="padding:10px; border:1px solid #ddd;">Donation Type</th>
                        <th style="padding:10px; border:1px solid #ddd;">Name</th>
                        <th style="padding:10px; border:1px solid #ddd;">Full Name</th>
                        <th style="padding:10px; border:1px solid #ddd;">Phone</th>
                        <th style="padding:10px; border:1px solid #ddd;">Email</th>
                        <th style="padding:10px; border:1px solid #ddd;">Address</th>
                        <th style="padding:10px; border:1px solid #ddd;">Price (₹)</th>
                        <th style="padding:10px; border:1px solid #ddd;">Paid Amount (₹)</th>
                        <th style="padding:10px; border:1px solid #ddd;">Date</th>
                        <th style="padding:10px; border:1px solid #ddd;">View Receipt</th>
                    </tr>
                </thead>
                <tbody>
    """)

    # --- Table Rows ---
    if all_donations:
        count = 1
        for row in all_donations:
            DonationType, RefID, Name, FullName, PhoneNumber, Email, Address, Price, PaidAmount, Date = row
            Price = float(Price) if Price else 0.0
            PaidAmount = float(PaidAmount) if PaidAmount else 0.0

            if "Project" in DonationType:
                badge_color = "#43a047"
                receipt_link = f"Receipt.py?type=project&id={RefID}"
            elif "Special" in DonationType:
                badge_color = "#fb8c00"
                receipt_link = f"Receipt.py?type=special&id={RefID}"
            else:
                badge_color = "#3949ab"
                receipt_link = f"Receipt.py?type=campaign&id={RefID}"

            print(f"""
            <tr style="background-color:{'#f9f9f9' if count%2==0 else '#ffffff'};">
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>{count}</td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>
                    <span style="background:{badge_color}; color:white; padding:3px 8px; border-radius:5px;">{DonationType}</span>
                </td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>{Name}</td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>{FullName or '-'}</td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>{PhoneNumber or '-'}</td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>{Email or '-'}</td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>{Address or '-'}</td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>₹ {Price:.2f}</td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center; color:green; font-weight:bold;'>₹ {PaidAmount:.2f}</td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>{Date}</td>
                <td style='border:1px solid #ddd; padding:8px; text-align:center;'>
                    <a href="{receipt_link}" target="_blank" 
                       style="background:#0288d1; color:white; padding:6px 12px; border-radius:5px; text-decoration:none; font-size:13px;">View Receipt</a>
                </td>
            </tr>
            """)
            count += 1
    else:
        print("""
            <tr>
                <td colspan='11' style='text-align:center; color:red; font-weight:bold; padding:12px;'>No donation history found.</td>
            </tr>
        """)

    # --- End HTML ---
    print("""
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """)

except Exception as e:
    print(f"<p style='color:red; text-align:center;'>Error: {e}</p>")
