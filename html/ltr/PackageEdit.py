#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector, sys, html
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header

print("Content-Type: text/html; charset=utf-8\n")

form = cgi.FieldStorage()
PackageID = form.getvalue("PackageID")

# ---------- DB Connection ----------
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# ---------- Fetch Package ----------
mycursor.execute("SELECT * FROM packagemaster WHERE id = %s", (PackageID,))
package = mycursor.fetchone()

if not package:
    print("<div class='alert alert-danger text-center mt-5'>Package not found!</div>")
    mycursor.close()
    mydb.close()
    import footer
    sys.exit()

# ---------- Fetch Project List ----------
mycursor.execute("SELECT id, ProjectTitle FROM projectmaster ORDER BY ProjectTitle")
projects = mycursor.fetchall()

# Project dropdown
project_options = "".join([
    f"<option value='{p['id']}' {'selected' if p['id']==package['ProjectID'] else ''}>{html.escape(p['ProjectTitle'])}</option>"
    for p in projects
])

# Status dropdown
status_options = "".join([
    f"<option value='{status}' {'selected' if status == package['Status'] else ''}>{status}</option>"
    for status in ["Active", "Inactive", "Pending"]
])

# ---------- HTML FORM ----------
print(f"""
<div class="container mt-5">
    <div class="card shadow-lg">
        <div class="card-header bg-primary text-white">
            <h4 class="mb-0">Edit Package Details</h4>
        </div>
        <div class="card-body">
            <form action="PackageUpdate.py" method="POST" class="needs-validation" novalidate>
                <input type="hidden" name="id" value="{package['id']}">

                <!-- Package ID (readonly) -->
                <div class="mb-3">
                    <label class="form-label fw-bold">Package ID</label>
                    <input type="text" class="form-control" value="{package['id']}" readonly>
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold">Project</label>
                    <select class="form-select" name="ProjectID" required>
                        <option value="">-- Select Project --</option>
                        {project_options}
                    </select>
                </div>

                <div class="row">
                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold">Package Name</label>
                        <input type="text" class="form-control" name="PackageName" value="{html.escape(package['PackageName'])}" required>
                    </div>
                    <div class="col-md-6 mb-3">
                        <label class="form-label fw-bold">Item Name</label>
                        <input type="text" class="form-control" name="ItemName" value="{html.escape(package['ItemName'])}" required>
                    </div>
                </div>

                <div class="row">
                    <div class="col-md-4 mb-3">
                        <label class="form-label fw-bold">Quantity</label>
                        <input type="number" class="form-control" name="Quantity" value="{package['Quantity']}" min="1" required>
                    </div>
                    <div class="col-md-4 mb-3">
                        <label class="form-label fw-bold">Price (₹)</label>
                        <input type="number" step="0.01" class="form-control" name="Price" value="{package['Price']}" min="0" required>
                    </div>
                    <div class="col-md-4 mb-3">
                        <label class="form-label fw-bold">Status</label>
                        <select class="form-select" name="Status" required>
                            {status_options}
                        </select>
                    </div>
                </div>

                <div class="mb-3">
                    <label class="form-label fw-bold">Description</label>
                    <textarea class="form-control" name="Description" rows="3">{html.escape(package['Description'] or '')}</textarea>
                </div>

                <div class="d-flex justify-content-between">
                    <a href="PackageList.py" class="btn btn-secondary">← Back to List</a>
                    <button type="submit" class="btn btn-success">Update Package</button>
                </div>
            </form>
        </div>
    </div>
</div>
""")

mycursor.close()
mydb.close()
import footer
