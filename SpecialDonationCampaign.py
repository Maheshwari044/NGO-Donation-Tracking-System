#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
import sys
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

import header

form = cgi.FieldStorage()
uid = form.getvalue("uid")

# Database Connection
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

# Fetch Campaign Records
query = """
SELECT id, ImageName, Title, Description, Date, Requirement, Quantity, Price, Status
FROM campaign
ORDER BY 
    CASE 
        WHEN Status='Active' THEN 1
        WHEN Status='Pending' THEN 2
        WHEN Status='Completed' THEN 3
        ELSE 4
    END
"""
mycursor.execute(query)
records = mycursor.fetchall()

# Page Layout
print("""
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">

<body style="background-color: rgba(233, 54, 155, 0.1);">
<div class="py-5">
  <div class="container">
    <div class="text-center mb-5">
      <h2 class="fw-bold text-primary">🎯 Our Campaigns 🎯</h2>
      <p class="text-muted">Explore our active and completed campaigns below</p>
    </div>
""")

if not records:
    print("<div class='text-center text-muted'><h5>No Campaigns Found 😔</h5></div>")
else:
    for i, row in enumerate(records):
        campaign_id, image_name, title, description, date, requirement, quantity, price, status = row
        image_path = f"/NGO/html/ltr/upload/Campaign/{campaign_id}/{image_name}"
        badge_class = "success" if status=="Completed" else "warning" if status=="Active" else "secondary"
        animation = "fade-right" if i % 2 == 0 else "fade-left"

        layout = "left" if i % 2 == 0 else "right"
        content = f"""
        <div class="mb-5" data-aos="{animation}">
          <div class="card shadow-lg border-0">
            <div class="row g-0 align-items-center">
        """
        if layout == "left":
            content += f"""
              <div class="col-md-4">
                <img src="{image_path}" class="img-fluid rounded-start" style="height:220px; object-fit:cover;">
              </div>
              <div class="col-md-8">
            """
        else:
            content += f"""
              <div class="col-md-8">
            """

        content += f"""
                <div class="card-body">
                  <h5 class="card-title text-primary fw-bold">{title}</h5>
                  <p class="card-text text-muted">{description[:120]}...</p>
                  <p><strong>Date:</strong> {date}</p>
                  <p><strong>Requirement:</strong> {requirement}</p>
                  <p><strong>Quantity:</strong> {quantity}</p>
                  <p><strong>Price:</strong> ₹{price:.2f}</p>
                  <p><strong>Status:</strong> <span class="badge bg-{badge_class}">{status}</span></p>
                  <a href="CampaignDetails.py?id={campaign_id}&uid={uid}" class="btn btn-outline-primary mt-2">View Details</a>
                </div>
              </div>
        """

        if layout == "right":
            content += f"""
              <div class="col-md-4">
                <img src="{image_path}" class="img-fluid rounded-end" style="height:220px; object-fit:cover;">
              </div>
            """

        content += "</div></div></div>"
        print(content)

print("""
  </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
<script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
<script>
  AOS.init({ duration: 1000, once: true });
</script>
""")

import footer
