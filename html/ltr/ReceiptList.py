#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys

# ✅ Ensure proper UTF-8 encoding
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

form = cgi.FieldStorage()
uid = form.getvalue("uid")  # donation ID

# ✅ Send UTF-8 content header
print("Content-Type: text/html; charset=utf-8\n")

if not uid:
    print("<script>alert('Missing Donation ID!'); window.history.back();</script>")
    exit()

try:
    # ---------------- Database Connection ----------------
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo"
    )
    cur = mydb.cursor()
    cur.execute("SELECT * FROM donation WHERE id=%s", (uid,))
    data = cur.fetchone()

    if not data:
        print("<p style='color:red; text-align:center;'>No receipt found for this donation.</p>")
        exit()

    # ---------------- Fetch Data ----------------
    id, project_id, project_name, user_id, fullname, phone, email, address, price, paid, date = data

    # ---------------- HTML Receipt ----------------
    print(f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Donation Receipt</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
        <style>
            body {{
                font-family: 'Poppins', sans-serif;
                background: #f4f6f9;
                padding: 40px;
            }}
            .receipt-container {{
                max-width: 750px;
                margin: auto;
                background: white;
                border-radius: 10px;
                box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
                padding: 40px;
            }}
            .header {{
                text-align: center;
                border-bottom: 3px solid #1565c0;
                padding-bottom: 15px;
                margin-bottom: 30px;
            }}
            .header img {{
                width: 90px;
                height: 90px;
            }}
            .header h2 {{
                color: #0d47a1;
                margin-top: 10px;
                font-weight: 600;
            }}
            table {{
                width: 100%;
                margin-top: 20px;
            }}
            td {{
                padding: 8px 5px;
                font-size: 15px;
            }}
            td:nth-child(1) {{
                font-weight: 600;
                color: #333;
                width: 35%;
            }}
            .footer {{
                margin-top: 40px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }}
            .signature {{
                text-align: right;
            }}
            .signature p {{
                margin-bottom: 2px;
            }}
            .thankyou {{
                text-align: center;
                margin-top: 40px;
                font-size: 18px;
                font-weight: 500;
                color: #2e7d32;
            }}
            .btn-download {{
                display: block;
                margin: 30px auto 0;
                text-align: center;
                background-color: #1565c0;
                color: white;
                padding: 10px 25px;
                border-radius: 8px;
                text-decoration: none;
                transition: all 0.3s ease;
            }}
            .btn-download:hover {{
                background-color: #0d47a1;
                text-decoration: none;
                color: #fff;
            }}
        </style>
    </head>
    <body>
        <div class="receipt-container">
            <div class="header">
                <img src="/NGO/images/icons/logoo.jpeg" alt="NGO Logo" style="height:50px;width:130px;"><br>
                <br>
            </div>

            <h4 class="text-center text-primary mb-3">Donation Receipt</h4>

            <table>
                <tr><td>Receipt No:</td><td>{id}</td></tr>
                <tr><td>Project Name:</td><td>{project_name}</td></tr>
                <tr><td>Donor Name:</td><td>{fullname}</td></tr>
                <tr><td>Phone:</td><td>{phone}</td></tr>
                <tr><td>Email:</td><td>{email}</td></tr>
                <tr><td>Address:</td><td>{address}</td></tr>
                <tr><td>Price:</td><td>₹ {float(price):.2f}</td></tr>
                <tr><td>Paid Amount:</td><td><b>₹ {float(paid):.2f}</b></td></tr>
                <tr><td>Date:</td><td>{date}</td></tr>
            </table>

            <div class="thankyou">
                ❤️ Thank you for your valuable support!
            </div>

            <div class="footer">
                <div class="left">
                    <p><b>Date:</b> {date}</p>
                </div>
                <div class="signature">
                    <p>_________________________</p>
                    <p><b>Authorized Signatory</b></p>
                </div>
            </div>

            <a href="DownloadReceipt.py?uid={id}" class="btn-download" style="display:none;">Download PDF</a>
        </div>
    </body>
    </html>
    """)

except Exception as e:
    print(f"<p style='color:red; text-align:center;'>Error: {e}</p>")
