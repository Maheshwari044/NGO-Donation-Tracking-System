#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys, smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header

form = cgi.FieldStorage()
donation_type = form.getvalue("type")
ref_id = form.getvalue("id")

if not donation_type or not ref_id:
    print("<script>alert('Invalid Request: Missing Required Fields.'); window.location='DonationHistory.py';</script>")
    exit()

# ---------- Database Connection ----------
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo"
)
cur = mydb.cursor()

# ---------- Table Selection ----------
if donation_type == "project":
    table = "donation"
    name_col = "ProjectName"
    query = f"SELECT {name_col}, FullName, PhoneNumber, Email, Address, Price, PaidAmount, Date FROM {table} WHERE id=%s"
elif donation_type == "special":
    table = "specialdonation_payment"
    name_col = "DonationName"
    query = f"SELECT {name_col}, FullName, PhoneNumber, Email, Address, Price, PaidAmount, Date FROM {table} WHERE id=%s"
elif donation_type == "campaign":
    table = "campaign_payment"
    name_col = "CampaignName"
    query = f"SELECT {name_col}, FullName, PhoneNumber, Email, Address, Price, PaidAmount, Date FROM {table} WHERE id=%s"
else:
    print("<h3 style='color:red;text-align:center;'>Invalid Donation Type!</h3>")
    exit()

cur.execute(query, (ref_id,))
record = cur.fetchone()

if not record:
    print("<h3 style='color:red;text-align:center;'>No record found!</h3>")
    exit()

# ---------- Fetch Data ----------
Name, FullName, Phone, Email, Address, Price, PaidAmount, Date = record
Price = float(Price or 0)
PaidAmount = float(PaidAmount or 0)

# ---------- Send Email ----------
try:
    sender_email = "maheshwarishevale90@gmail.com"
    receiver_email = Email
    password = "huow bxis wbwi ngev"  # Gmail App Password

    subject = "Donation Receipt Confirmation"
    body = f"""
    Dear {FullName},

    Thank you for your kind donation through our NGO.

    Donation Type : {donation_type.capitalize()}
    Donation Name : {Name}
    Amount Paid   : ₹{PaidAmount:.2f}
    Date          : {Date}

    Your contribution helps us make a positive impact. ❤️

    Regards,
    NGO Team
    """

    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = subject
    message.attach(MIMEText(body, "plain"))

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, password)
        server.send_message(message)

    # ✅ Success Alert after sending email
    print("""
    <script>
        alert('✅ Email sent successfully! A copy of your receipt has been emailed.');
    </script>
    """)

except Exception as e:
    print(f"<script>alert('❌ Email Error: {e}');</script>")

# ---------- HTML OUTPUT ----------
print(f"""
<html>
<head>
    <title>Donation Receipt</title>
</head>
<body style="font-family: Arial, sans-serif; background-color: #f4f6f7; margin: 0; padding: 0;">
    <div style="width: 750px; margin: 40px auto; background: #fff; padding: 30px; border-radius: 15px; 
                box-shadow: 0 4px 10px rgba(0,0,0,0.1);">

        <!-- Header with Logo -->
        <div style="display:flex; align-items:center; justify-content:space-between; border-bottom:3px solid #007bff; padding-bottom:10px;">
            <div style="display:flex; align-items:center;">
                <img src="/NGO/images/icons/logoo.jpeg" alt="NGO Logo" style="width:110px; height:50px; margin-right:15px;">
                <h2 style="color:#007bff; margin-left:40px;;">NGO Donation Receipt</h2>
            </div>
            <div style="text-align:right;">
                <p style="font-size:13px; color:#666; margin:0;">www.ngo.org</p>
                <p style="font-size:13px; color:#666; margin:0;">info@ngo.org</p>
            </div>
        </div>

        <div style="margin-top:25px;">
            <h3 style="color:#333; border-left:5px solid #007bff; padding-left:8px;">Donor Details</h3>
            <table style="width:100%; font-size:15px; margin-top:8px;">
                <tr><td style="padding:6px 0; color:#555;">Full Name:</td><td style="font-weight:bold;">{FullName}</td></tr>
                <tr><td style="padding:6px 0; color:#555;">Email:</td><td>{Email}</td></tr>
                <tr><td style="padding:6px 0; color:#555;">Phone:</td><td>{Phone}</td></tr>
                <tr><td style="padding:6px 0; color:#555;">Address:</td><td>{Address}</td></tr>
            </table>
        </div>

        <div style="margin-top:25px;">
            <h3 style="color:#333; border-left:5px solid #28a745; padding-left:8px;">Donation Details</h3>
            <table style="width:100%; font-size:15px; border-collapse:collapse; margin-top:10px;">
                <tr>
                    <th style="text-align:left; background:#007bff; color:#fff; padding:8px;">Donation Type</th>
                    <th style="text-align:left; background:#007bff; color:#fff; padding:8px;">Name</th>
                    <th style="text-align:right; background:#007bff; color:#fff; padding:8px;">Price (₹)</th>
                    <th style="text-align:right; background:#007bff; color:#fff; padding:8px;">Paid (₹)</th>
                </tr>
                <tr style="background:#f9f9f9;">
                    <td style="padding:8px;">{donation_type.capitalize()}</td>
                    <td style="padding:8px;">{Name}</td>
                    <td style="padding:8px; text-align:right;">{Price:.2f}</td>
                    <td style="padding:8px; text-align:right; color:green; font-weight:bold;">{PaidAmount:.2f}</td>
                </tr>
                <tr>
                    <td colspan="3" style="text-align:right; padding:8px; font-weight:bold;">Date:</td>
                    <td style="padding:8px; text-align:right;">{Date}</td>
                </tr>
            </table>
        </div>

        <div style="margin-top:30px; text-align:center; border-top:2px dashed #aaa; padding-top:15px;">
            <p style="font-size:14px; color:#555;">This is a computer-generated receipt. No signature required.</p>
            <p style="font-size:14px; color:#007bff;">For queries: info@ngo.org</p>
        </div>

        <div style="text-align:center; margin-top:25px;">
            <button onclick="window.print()" style="background-color:#007bff; color:white; padding:10px 25px; border:none; 
                    border-radius:5px; font-size:15px; cursor:pointer; box-shadow:0 2px 4px rgba(0,0,0,0.2);">
                🖨️ Print
            </button>
            <button onclick="window.print()" style="background-color:#28a745; color:white; padding:10px 25px; border:none; 
                    border-radius:5px; margin-left:10px; font-size:15px; cursor:pointer;">
                ⬇️ Download
            </button>
            <a href="DonationHistory.py?uid={form.getvalue('uid') or ''}" 
               style="margin-left:10px; background-color:#6c757d; color:white; padding:10px 25px; 
                      border-radius:5px; text-decoration:none; font-size:15px;">
               ← Back to History
            </a>
        </div>
    </div>
</body>
</html>
""")
