#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector
import sys

cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

import header  # common navbar

# ---------- Database Connection ----------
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
query = """SELECT id, para, footerpara, address, email, telephoneno, map FROM contact"""
mycursor.execute(query)
myresult = mycursor.fetchall()

# ---------- Generate Table Rows ----------
tr_html = ''
for x in myresult:
    cid, para, footerpara, address, email, telephoneno, mapurl = x
    tr_html += f"""
    <tr>
        <td><a href='ContactEdit.py?cid={cid}' class='btn btn-sm btn-primary'>Edit</a></td>
        <td>{cid}</td>
        <td class="text-start">{para}</td>
        <td class="text-start">{footerpara}</td>
        <td class="text-start">{address}</td>
        <td>{email}</td>
        <td>{telephoneno}</td>
        <td>
            <iframe src="{mapurl}" width="250" height="150" style="border:0;"
                allowfullscreen="" loading="lazy"></iframe>
        </td>
    </tr>
    """

# ---------- HTML Output ----------
print(f"""
<div class="page-wrapper">
    <!-- Breadcrumb -->
    <div class="page-breadcrumb bg-light py-3 mb-3 border-bottom shadow-sm">
        <div class="container">
            <div class="row align-items-center">
                <div class="col-6">
                    <h4 class="page-title text-primary fw-bold mb-0">Contact List</h4>
                    <ol class="breadcrumb mt-2">
                        <li class="breadcrumb-item"><a href="dashboard.py">Home</a></li>
                        <li class="breadcrumb-item active">Contact List</li>
                    </ol>
                </div>
                <div class="col-6 text-end">
                    <a href="contactadd.py" class="btn btn-success shadow-sm">+ Add New Contact</a>
                </div>
            </div>
        </div>
    </div>

    <!-- Contact Table -->
    <div class="container-fluid px-4">
        <div class="card shadow-lg border-0">
            <div class="card-header bg-dark text-white fw-bold">All Contact Records</div>
            <div class="card-body bg-light">
                <div class="table-responsive">
                    <table class="table table-bordered table-hover align-middle">
                        <thead class="table-dark text-center">
                            <tr>
                                <th>Action</th>
                                <th>Sr No.</th>
                                <th>Para</th>
                                <th>Footer Para</th>
                                <th>Address</th>
                                <th>Email</th>
                                <th>Telephone</th>
                                <th>Map</th>
                            </tr>
                        </thead>
                        <tbody class="text-center">
                            {tr_html if tr_html else "<tr><td colspan='8'>No contact records found.</td></tr>"}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>

<style>
    body {{
        background-color: #f8f9fa;
    }}
    .table th {{
        vertical-align: middle;
    }}
    .table td {{
        font-size: 15px;
        color: #333;
    }}
    iframe {{
        border-radius: 8px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.15);
    }}
</style>
""")

import footer