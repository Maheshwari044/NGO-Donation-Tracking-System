#!C:/Python310/python.exe
import cgitb, mysql.connector, sys
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
# print("Content-Type:text/html; charset=utf-8\n")

import header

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

# 🌟 HERO SLIDER
mycursor.execute("SELECT Image FROM slider ORDER BY id DESC LIMIT 5")
sliders = mycursor.fetchall()

# ❤️ ABOUT (existing fields only)
mycursor.execute("SELECT img1, img2, img3 FROM about LIMIT 1")
about = mycursor.fetchone()

# 📂 PROJECTS
mycursor.execute("SELECT id, ProjectImage, ProjectTitle, Description FROM projectmaster WHERE ProjectStatus='Active' ORDER BY id DESC LIMIT 3")
projects = mycursor.fetchall()

# 🎁 SPECIAL DONATIONS
mycursor.execute("SELECT id, Images, DonationTitle, Description FROM specialdonation WHERE Status='Ongoing' ORDER BY id DESC LIMIT 3")
special_donations = mycursor.fetchall()

# ✨ SPECIAL CAMPAIGNS
mycursor.execute("SELECT id, ImageName, Title, Description FROM campaign WHERE Status IN ('Ongoing','Active') ORDER BY id DESC LIMIT 3")
special_campaigns = mycursor.fetchall()

# ✨ SPECIAL CAMPAIGNS (popup + section साठी)
mycursor.execute("SELECT id, ImageName, Title, Description FROM campaign WHERE Status IN ('Ongoing','Active') ORDER BY id DESC LIMIT 1")
popup_campaign = mycursor.fetchone()

# --- HTML START ---
print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SPARSH | Home</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<link href="https://unpkg.com/aos@2.3.4/dist/aos.css" rel="stylesheet">
<script src="https://unpkg.com/aos@2.3.4/dist/aos.js"></script>
<script>AOS.init({duration:800, once:true});</script>
</head>
<body style="font-family:'Poppins',sans-serif;background:#f8f9fa;">
""")

# 🌈 HERO SLIDER
print("""
<div id="heroCarousel" class="carousel slide carousel-fade" data-bs-ride="carousel">
  <div class="carousel-inner">
""")

if sliders:
    for i, s in enumerate(sliders):
        active = "active" if i == 0 else ""
        print(f"""
        <div class="carousel-item {active}">
          <img src="/NGO/html/ltr/upload/slider/{s[0]}" class="d-block w-100" style="height:550px;object-fit:cover;">
          <div class="carousel-caption d-none d-md-block bg-dark bg-opacity-50 rounded-3 p-3" data-aos="fade-up">
            <h2 class="text-light fw-bold">Together We Can Make a Difference</h2>
            <p class="text-light">Join SPARSH in spreading kindness and hope ❤️</p>
          </div>
        </div>
        """)
else:
    print("""
    <div class="carousel-item active">
      <img src="/NGO/images/default.jpg" class="d-block w-100" style="height:550px;object-fit:cover;">
    </div>
    """)

print("""
  </div>
  <button class="carousel-control-prev" type="button" data-bs-target="#heroCarousel" data-bs-slide="prev">
    <span class="carousel-control-prev-icon"></span>
  </button>
  <button class="carousel-control-next" type="button" data-bs-target="#heroCarousel" data-bs-slide="next">
    <span class="carousel-control-next-icon"></span>
  </button>
</div>
""")

# ❤️ ABOUT SECTION (only images + static names/descriptions)
if about:
    img1, img2, img3 = about
    print(f"""
    <section class="py-5 bg-white text-center" data-aos="fade-up">
      <div class="container">
        <h2 class="fw-bold text-danger mb-5">About SPARSH</h2>
        <div class="row justify-content-center">
          <div class="col-md-4 mb-4" data-aos="zoom-in">
            <div class="card border-0 shadow-sm h-100">
              <img src="/NGO/html/ltr/upload/about/{img1}" class="card-img-top" style="height:250px;object-fit:cover;">
              <div class="card-body">
                <h5 class="fw-bold text-primary">Education for All</h5>
                <p class="text-secondary" style="font-size:14px;">We empower children with quality education and brighter futures.</p>
              </div>
            </div>
          </div>
          <div class="col-md-4 mb-4" data-aos="zoom-in">
            <div class="card border-0 shadow-sm h-100">
              <img src="/NGO/html/ltr/upload/about/{img2}" class="card-img-top" style="height:250px;object-fit:cover;">
              <div class="card-body">
                <h5 class="fw-bold text-primary">Healthcare Support</h5>
                <p class="text-secondary" style="font-size:14px;">Providing medical help and awareness to underprivileged communities.</p>
              </div>
            </div>
          </div>
          <div class="col-md-4 mb-4" data-aos="zoom-in">
            <div class="card border-0 shadow-sm h-100">
              <img src="/NGO/html/ltr/upload/about/{img3}" class="card-img-top" style="height:250px;object-fit:cover;">
              <div class="card-body">
                <h5 class="fw-bold text-primary">Feeding the Needy</h5>
                <p class="text-secondary" style="font-size:14px;">Delivering food and hope to those struggling for daily meals.</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
    """)
else:
    print("""
    <section class="py-5 text-center bg-white">
      <div class="container">
        <h2 class="fw-bold text-danger mb-4">About SPARSH</h2>
        <p class="text-secondary">SPARSH is dedicated to spreading kindness and improving lives.</p>
      </div>
    </section>
    """)

# 📂 PROJECTS
print("""
<section class="py-5 bg-light">
  <div class="container text-center">
    <h2 class="fw-bold text-danger mb-4" data-aos="fade-up">Our Projects</h2>
    <div class="row">
""")
for p in projects:
    print(f"""
      <div class="col-md-4 mb-4" data-aos="zoom-in">
        <div class="card border-0 shadow-sm h-100">
          <img src="/NGO/html/ltr/upload/Project/{p[0]}/{p[1]}" class="card-img-top" style="height:220px;object-fit:cover;">
          <div class="card-body">
            <h5 class="card-title text-primary">{p[2]}</h5>
            <p class="text-secondary">{p[3][:90]}...</p>
          </div>
        </div>
      </div>
    """)
print("</div></div></section>")

# 🎁 SPECIAL DONATIONS
print("""
<section class="py-5">
  <div class="container text-center">
    <h2 class="fw-bold text-danger mb-4" data-aos="fade-up">Special Donations</h2>
    <div class="row">
""")
for s in special_donations:
    print(f"""
      <div class="col-md-4 mb-4" data-aos="fade-up">
        <div class="card border-0 shadow-sm h-100">
          <img src="/NGO/html/ltr/upload/SpecialDonation/{s[0]}/{s[1]}" class="card-img-top" style="height:220px;object-fit:cover;">
          <div class="card-body">
            <h5 class="card-title text-primary">{s[2]}</h5>
            <p class="text-secondary">{s[3][:90]}...</p>
          </div>
        </div>
      </div>
    """)
print("</div></div></section>")

# ✨ SPECIAL CAMPAIGNS
print("""
<section class="py-5 bg-white">
  <div class="container text-center">
    <h2 class="fw-bold text-danger mb-4" data-aos="fade-up">Special Campaigns</h2>
    <div class="row">
""")
for sc in special_campaigns:
    print(f"""
      <div class="col-md-4 mb-4" data-aos="zoom-in">
        <div class="card border-0 shadow-sm h-100">
          <img src="/NGO/html/ltr/upload/Campaign/{sc[0]}/{sc[1]}" class="card-img-top" style="height:220px;object-fit:cover;">
          <div class="card-body">
            <h5 class="card-title text-primary">{sc[2]}</h5>
            <p class="text-secondary">{sc[3][:90]}...</p>
          </div>
        </div>
      </div>
    """)
print("</div></div></section>")

#popup
if popup_campaign:
    id, image, title, desc = popup_campaign
    print(f"""
    <div class="modal fade" id="specialPopup" tabindex="-1">
      <div class="modal-dialog modal-lg modal-dialog-centered">
        <div class="modal-content shadow-lg">
          <div class="modal-header bg-danger text-white">
            <h5 class="modal-title fw-bold">🎯 Special Campaign: {title}</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body text-center">
            <img src="/NGO/html/ltr/upload/Campaign/{id}/{image}" 
                 class="img-fluid rounded mb-3" style="max-height:250px;object-fit:cover;">
            <p class="text-secondary">{desc}</p>
            <a href="CampaignDetails.py?id={id}" class="btn btn-primary px-4 fw-bold">View Campaign</a>
            <div class="mt-3">
              <button class="btn btn-outline-secondary btn-sm me-2" onclick="remindLater()">Remind Me Later</button>
              <button class="btn btn-outline-danger btn-sm" onclick="dontShowToday()">Don't Show Again Today</button>
            </div>
          </div>
        </div>
      </div>
    </div>
    """)
else:
    print("""
    <div class="modal fade" id="specialPopup" tabindex="-1">
      <div class="modal-dialog modal-dialog-centered">
        <div class="modal-content">
          <div class="modal-body text-center text-muted">
            <p>No special campaign available currently.</p>
          </div>
        </div>
      </div>
    </div>
    """)

# 💌 FOOTER
print("""
<footer class="py-4 text-center text-secondary bg-light" data-aos="fade-up">
  <p>© 2025 <strong class="text-danger">SPARSH NGO</strong> | Empowering Humanity with Compassion 💖</p>
</footer>
</body>
</html>
""")
print("""
<!-- Bootstrap JS Bundle -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
      <script>
// ✅ Login + popup logic
document.addEventListener("DOMContentLoaded", function(){
    const uid = localStorage.getItem("uid");
    if(!uid){
        alert("Please login first!");
        window.location.href = "Login.py";
        return;
    }

    const today = new Date().toISOString().slice(0,10);
    const lastClosed = localStorage.getItem("popupClosedDate");

   
    if(lastClosed !== today){
        const popupModal = new bootstrap.Modal(document.getElementById('specialPopup'));
        popupModal.show();
    }
});

function remindLater(){
    const popupModal = bootstrap.Modal.getInstance(document.getElementById('specialPopup'));
    popupModal.hide();
}

function dontShowToday(){
    const today = new Date().toISOString().slice(0,10);
    localStorage.setItem("popupClosedDate", today);
    const popupModal = bootstrap.Modal.getInstance(document.getElementById('specialPopup'));
    popupModal.hide();
}
</script>

</head>
<body>

""")

import footer