#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys
import html

# print("Content-Type: text/html; charset=utf-8\n")
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header
form = cgi.FieldStorage()
uid = form.getvalue("uid")
# print(uid)


try:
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
    mycursor.execute("SELECT id, ProjectTitle,Description, ProjectImage, ProjectStatus FROM projectmaster ORDER BY id DESC;")
    myresult = mycursor.fetchall()
    # print(myresult)

    print(f"<!-- Fetched {len(myresult)} projects -->")  # DEBUG

    if not myresult:
        proj_html = "<p style='text-align:center; color:red;'>No projects found!</p>"
    else:
        proj_html = ""
        for x in myresult:
            pid = x[0]
            title = html.escape(x[1])
            desc = html.escape(x[2])
            img_file = x[3] if x[3] else "default.png"
            status = html.escape(x[4])

            proj_html += f"""
            <div onmouseover="this.style.transform='translateY(-6px)'; this.style.boxShadow='0 8px 20px rgba(0,0,0,0.15)';"
                 onmouseout="this.style.transform='translateY(0)'; this.style.boxShadow='0 4px 12px rgba(0,0,0,0.1)';"
                 style="width:30%; min-width:280px; background:#fff; border-radius:20px;
                        box-shadow:0 4px 12px rgba(0,0,0,0.1); overflow:hidden; text-align:center;
                        padding-bottom:20px; transition:all 0.3s ease;">
                <img src='html/ltr/upload/project/{pid}/{img_file}' style='width:90%; height:230px; object-fit:cover; border-radius:15px;
                                transition:transform 0.3s ease;''>
                <h3 style='font-size:20px; font-weight:600; color:#333; margin-top:15px;'>{title}</h3>
                <p style='font-size:15px; color:#666; margin:10px 20px;'> {desc}</p>
                <p>Status: {status}</p>
                 <a href='ProjectDetails.py?uid={uid}&&pid={pid}'
                   onmouseover="this.style.backgroundColor='#256e46'; this.style.transform='scale(1.05)';"
                   onmouseout="this.style.backgroundColor='#2e8b57'; this.style.transform='scale(1)';"
                   style='display:inline-block; margin-top:10px; background-color:#2e8b57; color:#fff;
                          padding:8px 18px; border-radius:25px; text-decoration:none; font-size:14px;
                          transition:all 0.3s ease;'>
                    Read More
                </a>
                
            </div>
            """
except mysql.connector.Error as err:
    proj_html = f"<p style='color:red;'>Database Error: {err}</p>"
finally:
    if 'mycursor' in locals():
        mycursor.close()
    if 'mydb' in locals():
        mydb.close()


# ------------------ Print HTML ------------------
print(f"""
<div style="background-color:#f9f9f9; margin-top:30px; padding-bottom:100px;">
    <div class="container" style="width:90%; margin:auto;">
        <h2 style="text-align:center; margin-top:40px; font-size:28px; color:#2e8b57; font-weight:bold;">
            Our Projects
        </h2>
        <div style="display:flex; flex-wrap:wrap; justify-content:space-around; margin-top:40px; gap:30px;">
            {proj_html}
        </div>
    </div>
</div>
""")
print("""
<!-- Bootstrap JS Bundle -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
""")

import footer
