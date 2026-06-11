#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, os, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
pid = form.getvalue("pid")

# DB Connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    use_pure=True
)
cur = mydb.cursor()
cur.execute("SELECT * FROM projectmaster WHERE id=%s", (pid,))
data = cur.fetchone()

if data:
    id, ProjectTitle, Description, ProjectImage, ProjectStatus = data

    # --- Fix image path ---
    if ProjectImage:
        if ProjectImage.startswith("/"):
            web_img_path = ProjectImage
            server_img_path = f"C:/xampp/htdocs{ProjectImage.replace('/', os.sep)}"
        else:
            server_img_path = f"C:/xampp/htdocs/NGO/html/ltr/upload/project/{pid}/{ProjectImage}"
            if os.path.exists(server_img_path):
                web_img_path = f"/NGO/html/ltr/upload/project/{pid}/{ProjectImage}"
            else:
                web_img_path = "/NGO/html/ltr/upload/default.png"
    else:
        web_img_path = "/NGO/html/ltr/upload/default.png"

    # --- Print form ---
    print(f"""
    <h2 style="text-align:center;color:#1976d2;margin-top:50px;">Edit Project</h2>
    <form action="ProjectMUpdate.py" method="post" enctype="multipart/form-data"
          style="width:70%;margin:auto;background:#fff;padding:30px;border-radius:15px;">
        <input type="hidden" name="pid" value="{pid}">

        <label>Sr No:</label><br>
        <input type="text" name="id" value="{id}" readonly style="width:100%;padding:8px;margin-bottom:10px;background:#f5f5f5; color:#555;"><br>

        <label>Project Title:</label><br>
        <input type="text" name="ProjectTitle" value="{ProjectTitle}" required style="width:100%;padding:8px;margin-bottom:10px;"><br>

        <label> Description:</label><br>
        <textarea name="Description" rows="4" style="width:100%;padding:8px;margin-bottom:10px;">{Description}</textarea><br>

        <label>Current Image:</label><br>
        <img src="{web_img_path}" width="100" style="border-radius:10px;"><br><br>

        <label>Upload New Image:</label><br>
        <input type="file" name="ProjectImage"><br><br>

        <label>Project Status:</label><br>
        <select name="ProjectStatus" style="width:100%;padding:8px;margin-bottom:10px;">
            <option {"selected" if ProjectStatus=="Active" else ""}>Active</option>
            <option {"selected" if ProjectStatus=="Completed" else ""}>Completed</option>
        </select><br>

        <input type="submit" value="Update Project"
               style="background:#1976d2;color:white;padding:10px 20px;border:none;border-radius:8px;">
    </form>
    """)
else:
    print("<h3>Project not found!</h3>")
import footer
