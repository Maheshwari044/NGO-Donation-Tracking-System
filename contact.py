#!C:/Python310/python.exe             
import cgi                   
import cgitb
cgitb.enable()     
#print("Content-Type:text/html\n")
import mysql.connector
#print("Content-Type:text/html\n")
import header
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
#mycursor = mydb.cursor()
mycursor = mydb.cursor()
query=f"""select * from contact"""
mycursor.execute(query)
myresult=mycursor.fetchone()

print("""
<!-- ✅ FontAwesome ICON LINK (important) -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">

<!-- Contact Section Start -->
<div class="container-fluid py-5" style="background: linear-gradient(135deg,#f6f9ff,#eef5ff);">
    <div class="container py-5">

        <!-- Title -->
        <div class="mx-auto text-center" style="max-width:750px;">
            <h4 style="color:#0d6efd; text-transform:uppercase; border-bottom:3px solid #0d6efd; display:inline-block; padding:8px 20px; border-radius:40px; font-size:20px; box-shadow:0 2px 6px rgba(0,0,0,0.15);">
               Contact Us
            </h4>
            <h1 style="font-size:45px; font-weight:800; margin-top:15px; color:#1c1c1c;">
               Get In Touch With Us
            </h1>
            <p style="margin-top:15px; font-size:18px; color:#495057;">
                """+str(myresult[1])+"""
            </p>
        </div>

        <div class="row g-4 mt-4 mb-5">

            <!-- Address -->
            <div class="col-lg-4">
                <div style="padding:25px; text-align:center; background:#fff; border-radius:12px; box-shadow:0px 3px 10px rgba(0,0,0,0.15); transition:.3s;">
                    <div style="background:#0d6efd; height:65px; width:65px; display:flex; justify-content:center; align-items:center; border-radius:50%; margin:auto; margin-bottom:15px;">
                    <i class="fa-solid fa-location-dot" style="font-size:28px; color:white;"></i>
                </div>

                    <h5 style="font-weight:700; color:#0d6efd;">Our Address</h5>
                    <p style="color:#6c757d; font-size:16px;">"""+str(myresult[3])+"""</p>
                </div>
            </div>

            <!-- Email -->
            <div class="col-lg-4">
                <div style="padding:25px; text-align:center; background:#fff; border-radius:12px; box-shadow:0px 3px 10px rgba(0,0,0,0.15); transition:.3s;">
                    <div style="background:#0d6efd; height:65px; width:65px; display:flex; justify-content:center; align-items:center; border-radius:50%; margin:auto; margin-bottom:15px;">
                    <i class="fa-solid fa-envelope" style="font-size:28px; color:white;"></i>
                </div>

                    <h5 style="font-weight:700; color:#0d6efd;">Mail Us</h5>
                    <p style="color:#6c757d; font-size:16px;">"""+str(myresult[4])+"""</p>
                </div>
            </div>

            <!-- Phone -->
            <div class="col-lg-4">
                <div style="padding:25px; text-align:center; background:#fff; border-radius:12px; box-shadow:0px 3px 10px rgba(0,0,0,0.15); transition:.3s;">
                    <div style="background:#0d6efd; height:65px; width:65px; display:flex; justify-content:center; align-items:center; border-radius:50%; margin:auto; margin-bottom:15px;">
                    <i class="fa-solid fa-phone" style="font-size:28px; color:white;"></i>
                </div>

                    <h5 style="font-weight:700; color:#0d6efd;">Call Us</h5>
                    <p style="color:#6c757d; font-size:16px;">"""+str(myresult[5])+"""</p>
                </div>
            </div>
        </div>

        <div class="row g-5">

            <!-- Contact Form -->
            <div class="col-lg-6">
                <div style="padding:30px; background:#fff; border-radius:15px; box-shadow:0 4px 12px rgba(0,0,0,0.15);">
                    <form>
                        <input type="text" class="form-control" placeholder="Your Name"
                        style="padding:12px; border:2px solid #0d6efd; border-radius:30px; margin-bottom:20px;">
                        
                        <input type="email" class="form-control" placeholder="Your Email"
                        style="padding:12px; border:2px solid #0d6efd; border-radius:30px; margin-bottom:20px;">
                        
                        <textarea class="form-control" rows="6" placeholder="Your Message"
                        style="border:2px solid #0d6efd; border-radius:15px; margin-bottom:20px;"></textarea>
                        
                        <button class="btn btn-primary" type="submit"
                        style="width:100%; padding:12px; border-radius:30px; font-weight:bold;">
                            Send Message
                        </button>
                    </form>
                </div>
            </div>

            <!-- Map -->
            <div class="col-lg-6">
                <div style="border:3px solid #0d6efd; border-radius:15px; overflow:hidden; height:400px; box-shadow:0px 4px 12px rgba(0,0,0,0.2);">
                    <iframe src=\""""+str(myresult[6])+"""\" class="w-100 h-100" allowfullscreen="" loading="lazy"></iframe>
                </div>
            </div>

        </div>
    </div>
</div>
<!-- Contact Section End -->
""")
print("""
<!-- Bootstrap JS Bundle -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
""")

import footer
