#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys, header
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

# print("Content-Type:text/html; charset=utf-8\n")

# --- Database Connection ---
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo"
)
cur = mydb.cursor()
cur.execute("SELECT * FROM about")
myresult = cur.fetchone()

if myresult:
    print(f"""
    <html>
    <head>
        <title>About Us - NGO</title>
        <style>
            body {{
                font-family: 'Poppins', sans-serif;
                background: linear-gradient(to bottom right, #e8f0ff, #ffffff);
                margin: 0;
                padding: 0;
                overflow-x: hidden;
            }}
            h1, h2, h3 {{
                font-family: 'Merriweather', serif;
            }}
            .fadeIn {{
                animation: fadeIn 1.5s ease-in-out;
            }}
            @keyframes fadeIn {{
                from {{ opacity: 0; transform: translateY(30px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}
            .zoom:hover {{
                transform: scale(1.05);
                transition: all 0.4s ease;
            }}
            .section-title {{
                text-align: center;
                color: #1976d2;
                font-size: 45px;
                font-weight: 800;
                letter-spacing: 1px;
                text-transform: uppercase;
                margin-top: 90px;
                margin-bottom: 40px;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
            }}
            .card {{
                width: 350px;
                background: #fff;
                border-radius: 15px;
                box-shadow: 0 6px 20px rgba(0,0,0,0.1);
                transition: 0.4s;
                overflow: hidden;
                margin: 20px;
            }}
            .card:hover {{
                transform: translateY(-10px);
                box-shadow: 0 10px 25px rgba(0,0,0,0.2);
            }}
            .card img {{
                width: 100%;
                height: 230px;
                object-fit: cover;
                border-top-left-radius: 15px;
                border-top-right-radius: 15px;
            }}
            .card-content {{
                padding: 20px;
            }}
            .card-content h3 {{
                font-size: 20px;
                color: #0a2a43;
                margin-bottom: 12px;
            }}
            .card-content p {{
                color: #555;
                font-size: 15px;
                line-height: 1.7;
                text-align: justify;
            }}
            .about-section {{
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 30px;
                padding: 50px 0;
            }}
            .story-mission {{
                width: 85%;
                margin: auto;
                background: #fff;
                padding: 60px;
                border-radius: 20px;
                box-shadow: 0 8px 25px rgba(0,0,0,0.1);
                margin-top: 60px;
                animation: fadeIn 1.5s ease-in-out;
            }}
            .story-mission h3 {{
                font-size: 28px;
                color: #1565c0;
                margin-bottom: 15px;
                border-left: 5px solid #1565c0;
                padding-left: 10px;
            }}
            .story-mission p {{
                color: #444;
                line-height: 1.8;
                font-size: 16px;
                text-align: justify;
            }}
            .story-img {{
                width: 40%;
                border-radius: 15px;
                box-shadow: 0 5px 15px rgba(0,0,0,0.2);
            }}
            .row {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 40px;
                margin-bottom: 60px;
            }}
            @media (max-width: 768px) {{
                .story-img {{
                    width: 100%;
                }}
                .row {{
                    flex-direction: column;
                }}
            }}
        </style>
    </head>
    <body>

    <!-- ABOUT TITLE -->
    <section class="fadeIn">
        <h1 class="section-title">About Us</h1>
    </section>

    <!-- 3 CARDS -->
    <div class="about-section fadeIn">
        <!-- Card 1 -->
        <div class="card zoom">
            <img src='html/ltr/upload/about/{myresult[2]}' alt="About Image 1">
            <div class="card-content">
                <center><h3>{myresult[5]}</h3></center>
                <p>{myresult[8]}</p>
            </div>
        </div>

        <!-- Card 2 -->
        <div class="card zoom">
            <img src='html/ltr/upload/about/{myresult[3]}' alt="About Image 2">
            <div class="card-content">
                <center><h3>{myresult[6]}</h3></center>
                <p>{myresult[9]}</p>
            </div>
        </div>

        <!-- Card 3 -->
        <div class="card zoom">
            <img src='html/ltr/upload/about/{myresult[4]}' alt="About Image 3">
            <div class="card-content">
                <center><h3>{myresult[7]}</h3></center>
                <p>{myresult[10]}</p>
            </div>
        </div>
    </div>

    <!-- OUR STORY -->
    <div class="story-mission fadeIn">
        <div class="row">
            <div style="flex:1;">
                <h3>{myresult[11]}</h3>
                <p>{myresult[12]}</p>
            </div>
            <img src="html/ltr/upload/about/{myresult[13]}" class="story-img" alt="Our Story">
        </div>
    </div>

    <!-- OUR MISSION -->
    <div class="story-mission fadeIn">
        <div class="row">
            <img src="html/ltr/upload/about/{myresult[14]}" class="story-img" alt="Our Mission">
            <div style="flex:1;">
                <h3>{myresult[15]}</h3>
                <p>{myresult[16]}</p>
            </div>
        </div>
    </div>

    <!-- Bootstrap Bundle -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>

    </body>
    </html><br><br>
    """)
else:
    print("<h3 style='text-align:center;color:red;'>No About Data Found!</h3>")

import footer
