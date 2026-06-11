#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header

print("Content-Type:text/html; charset=utf-8\n")

# ---------- DB Connection ----------
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True
)
mycursor = mydb.cursor(dictionary=True)

# ---------- Fetch Project List ----------
mycursor.execute("SELECT id, ProjectTitle FROM projectmaster ORDER BY ProjectTitle")
projects = mycursor.fetchall()

# ---------- Project Options ----------
project_options = "".join([f"<option value='{p['id']}'>{p['ProjectTitle']}</option>" for p in projects])

# ---------- HTML ----------
print(f"""
<div class="container mt-5">
    <div class="card shadow">
        <div class="card-header bg-primary text-white">
            <h4 class="mb-0">Add Package Details</h4>
        </div>
        <div class="card-body">
            <form action="PackageBackEnd.py" method="post">

                <div class="row mb-3">
                    <div class="col-md-6">
                        <label class="form-label">Select Project</label>
                        <select name="ProjectID" class="form-select" required>
                            <option value="">-- Select Project --</option>
                            {project_options}
                        </select>
                    </div><br>
                    <div class="col-md-6">
                        <label class="form-label">Package Name</label>
                        <input type="text" name="PackageName" class="form-control" required>
                    </div>
                </div>

                <div class="row mb-3">
                    <div class="col-md-6">
                        <label class="form-label">Item Name</label>
                        <input type="text" name="ItemName" class="form-control" required>
                    </div><br>
                    <div class="col-md-3">
                        <label class="form-label">Quantity</label>
                        <input type="number" name="Quantity" class="form-control" min="1" required>
                    </div><br>
                    <div class="col-md-3">
                        <label class="form-label">Price (₹)</label>
                        <input type="number" step="10" name="Price" class="form-control" required>
                    </div>
                </div>

                

                <div class="row mb-3">
                    <div class="col-md-6">
                        <label class="form-label">Status</label>
                        <select name="Status" class="form-select" required>
                            
                            <option value="Active">Active</option>
                            <option value="Completed">Completed</option>
                        </select>
                    </div>
                </div>

                <div class="mb-3">
                    <label class="form-label">Description</label>
                    <textarea name="Description" class="form-control" rows="3"></textarea>
                </div>

                <button type="submit" class="btn btn-success">Submit</button>
            </form>
        </div>
    </div>
</div>
""")

import footer
