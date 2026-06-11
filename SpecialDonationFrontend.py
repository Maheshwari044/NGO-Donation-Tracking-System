#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

# print("Content-Type:text/html\n")

import header

# ✅ Get uid from URL
form = cgi.FieldStorage()
uid = form.getvalue("uid")  # Get uid (may be None if user not logged in)

# ✅ Database Connection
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

# ✅ Fetch all special donations sorted by status
query = """
SELECT id, DonationTitle, Description, Requirement, Quantity, Price, Status, Images 
FROM specialdonation
ORDER BY 
    CASE 
        WHEN Status='Ongoing' THEN 1
        WHEN Status='Pending' THEN 2
        WHEN Status='Completed' THEN 3
        ELSE 4
    END
"""
mycursor.execute(query)
records = mycursor.fetchall()

# ✅ HTML Start
print(f"""
<body style="background-color: rgba(30, 144, 255, 0.3); font-family: Arial, sans-serif;">
<div class="container py-5">
    <div class="text-center mb-5">
        <h2 class="fw-bold text-primary">✨ Special Donations ✨</h2>
        <p class="text-dark">Browse our active and completed donation campaigns</p>
    </div>

    <div class="row g-4">
""")

# ✅ No Records
if not records:
    print("""
        <div class="col-12 text-center text-dark">
            <h5>No Special Donations Found 😔</h5>
        </div>
    """)

# ✅ Records Loop
else:
    for row in records:
        id = row[0]
        title = row[1]
        desc = row[2]
        requirement = row[3]
        quantity = row[4]
        price = row[5]
        status = row[6]
        images = row[7] if row[7] else "default.jpg"

        image_path = f"/NGO/html/ltr/upload/SpecialDonation/{id}/{images}"
        badge_class = "success" if status == "Completed" else "warning" if status == "Ongoing" else "secondary"

        print(f"""
        <div class="col-md-4 col-sm-6">
            <div class="card shadow-lg border-0 h-100" style="border-radius: 15px; overflow:hidden;">
                <img src="{image_path}" class="card-img-top" style="height:230px; object-fit:cover;">
                <div class="card-body d-flex flex-column">
                    <h5 class="card-title text-primary">{title}</h5>
                    <p class="card-text text-muted small">{desc[:100]}...</p>
                    <p><strong>Requirement:</strong> {requirement}</p>
                    <p><strong>Quantity:</strong> {quantity}</p>
                    <p><strong>Price:</strong> ₹{price:.2f}</p>
                    <p>
                        <strong>Status:</strong>
                        <span class="badge bg-{badge_class}">{status}</span>
                    </p>
                    <a href="SpecialDonationDetails.py?id={id}&uid={uid}" class="btn btn-outline-primary mt-auto w-100">
                        View Details
                    </a>
                </div>
            </div>
        </div>
        """)

# ✅ HTML End
print("""
    </div>
</div>

<!-- Bootstrap JS Bundle -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>

<!-- Animate.css -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css"/>

<!-- Animation on Scroll -->
<script>
const cards = document.querySelectorAll('.card');
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('animate__animated', 'animate__fadeInUp');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.1 });
cards.forEach(card => observer.observe(card));
</script>
</body>
""")

import footer
