#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

import header

form = cgi.FieldStorage()
campaign_id = form.getvalue("id")
uid = form.getvalue("uid")

if not campaign_id:
    print("<div class='text-center text-danger mt-5'><h4>Invalid Request: Campaign ID Missing!</h4></div>")
    import footer
    exit()

mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()
mycursor.execute("SELECT * FROM campaign WHERE id=%s", (campaign_id,))
record = mycursor.fetchone()

if not record:
    print("<div class='text-center text-danger mt-5'><h4>Campaign Not Found!</h4></div>")
else:
    campaign_id, image_name, title, description, date, requirement, quantity, price, status = record
    image_path = f"/NGO/html/ltr/upload/Campaign/{campaign_id}/{image_name}"
    badge_class = "success" if status == "Completed" else "warning" if status == "Active" else "secondary"

    print(f"""
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">

    <body style="background: linear-gradient(120deg, #e9369b 0%, #f5a5d5 100%); min-height:100vh;">
      <div class="container py-5">
        <div class="card shadow-lg border-0 rounded-4 overflow-hidden" style="background: rgba(255,255,255,0.95);">
          <div class="row g-0">
            <div class="col-md-5 text-center p-3">
              <img src="{image_path}" class="img-fluid rounded shadow" style="height:300px; object-fit:cover;">
            </div>
            <div class="col-md-7 d-flex align-items-center">
              <div class="card-body p-4">
                <h2 class="fw-bold mb-3 text-primary">{title}</h2>
                <p class="text-muted">{description}</p>
                <hr>
                <p><strong>Date:</strong> {date}</p>
                <p><strong>Requirement:</strong> {requirement}</p>
                <p><strong>Quantity:</strong> {quantity}</p>
                <p><strong>Price:</strong> ₹{price:.2f}</p>
                <p><strong>Status:</strong> <span class="badge bg-{badge_class}">{status}</span></p>
   
                

                <form action="CampaignPay.py" method="post">
  <input type="hidden" name="id" value="{campaign_id}">
  <input type="hidden" name="uid" value="{uid}">
  
  <label>Enter Donation Amount (₹):</label>
  <input type="number" name="PaidAmount" min="100" required class="form-control" placeholder="Enter amount">

  <button type="submit" class="btn btn-danger mt-3">💖 Donate Now</button>
</form>




                
              </div>
            </div>
          </div>
        </div>
      </div>
    </body>
    """)
print("""
<!-- Bootstrap JS Bundle -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
""")    

import footer
