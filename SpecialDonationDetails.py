#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
from decimal import Decimal
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

# print("Content-Type:text/html\n")
import header

form = cgi.FieldStorage()
donation_id = form.getvalue("id")
uid = form.getvalue("uid")

if not donation_id or not uid:
    print("<h3 style='color:red; text-align:center;'>Invalid Request: Missing Required Fields.</h3>")
    import footer
    sys.exit()

# ✅ Database Connection
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True
)
mycursor = mydb.cursor()

# ✅ Fetch Donation Record
mycursor.execute("SELECT * FROM specialdonation WHERE id=%s", (donation_id,))
record = mycursor.fetchone()

print('<body style="background-color:rgba(233,54,155,0.1); font-family:Poppins, sans-serif;">')

if not record:
    print("<h4 class='text-dark text-center mt-5'>Donation Record Not Found!</h4>")
else:
    id = record[0]
    image = record[1]
    title = record[2]
    description = record[3]
    requirement = record[4]
    quantity = record[5]
    price = float(record[6]) if isinstance(record[6], Decimal) else record[6]
    status = record[7]

    image_path = f"/NGO/html/ltr/upload/SpecialDonation/{id}/{image}"
    badge_class = "success" if status == "Completed" else "warning"

    print(f"""
    <div class="container mt-5 mb-5">
        <div class="card shadow-lg border-0 p-4" style="border-radius:20px; background-color:#fff;">
            <div class="row g-4 align-items-center">

                <div class="col-md-5">
                    <img src="{image_path}" alt="{title}"
                        class="img-fluid rounded" style="object-fit:cover; width:100%; height:320px;">
                </div>

                <div class="col-md-7">
                    <h3 class="text-primary fw-bold mb-3">{title}</h3>
                    <p style="font-size:16px; color:#444;">{description}</p>
                    <p><strong>Requirement:</strong> {requirement}</p>
                    <p><strong>Quantity:</strong> {quantity}</p>
                    <p><strong>Target Amount:</strong> ₹{price:.2f}</p>
                    <p><strong>Status:</strong> <span class="badge bg-{badge_class}">{status}</span></p>

                    <form action="DonateNow.py" method="post" class="mt-4">
                        <input type="hidden" name="id" value="{id}">
                        <input type="hidden" name="uid" value="{uid}">
                        <input type="hidden" name="Price" value="{price}">

                        <label for="PaidAmount" style="font-weight:600; color:#333;">Enter Donation Amount (₹):</label>
                        <input type="number" name="PaidAmount" id="PaidAmount" min="1" required
                            placeholder="Enter amount"
                            style="width:100%; padding:10px; margin-top:8px; border-radius:8px;
                            border:1px solid #ccc; font-size:15px;">

                        <button type="submit"
                            style="margin-top:25px; background-color:#2e8b57; color:#fff; border:none;
                            padding:10px 25px; border-radius:25px; font-size:16px; cursor:pointer;">
                            Proceed to Payment
                        </button>
                    </form>
                </div>
            </div>
        </div>
    </div>
    """)

print("""
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
""")
import footer
