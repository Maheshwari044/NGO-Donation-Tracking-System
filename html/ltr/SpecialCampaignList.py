#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import sys, cgi, cgitb, mysql.connector
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

import header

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

# ---------- Fetch Campaign Data ----------
mycursor.execute("SELECT * FROM campaign")
myresult = mycursor.fetchall()

# ---------- Generate Table Rows ----------
tr_html = ""
for x in myresult:
    campaign_id = x[0]
    image_name = x[1] if x[1] else "default.jpg"
    title = x[2]
    description = x[3]
    date = x[4]
    requirement = x[5]
    quantity = x[6]
    price = x[7]
    status = x[8] if len(x) > 8 and x[8] else "Pending"

    tr_html += f"""
    <tr>
        <td>
            <a href='SpecialCampaignDelete.py?empid={campaign_id}' style='color:red; margin-right:10px;'>
                <i class='fa fa-trash'></i>
            </a>
            <a href='SpecialCampaignEdit.py?empid={campaign_id}' style='color:blue;'>
                <i class='fa fa-pencil'></i>
            </a>
        </td>
        <td>{campaign_id}</td>
        <td><img src='/NGO/html/ltr/upload/campaign/{campaign_id}/{image_name}' width='100' height='80' style='border-radius:10px; border:1px solid #ccc;'></td>
        <td>{title}</td>
        <td>{description}</td>
        <td>{date}</td>
        <td>{requirement}</td>
        <td>{quantity}</td>
        <td>₹{price}</td>
        <td>{status}</td>
    </tr>
    """

# ---------- HTML Output ----------
print(f"""
<div class='page-wrapper' style='margin-left:250px;'>
    <div class='page-breadcrumb'>
        <div class='row'>
            <div class='col-5 align-self-center'>
                <h4 class='page-title'>Special Campaign List</h4>
            </div>
        </div>
    </div>

    <div class='container-fluid'>
        <div class='row'>
            <div class='col-12'>
                <div class='card'>
                    <div class='card-body'>
                        <h4 class='card-title'>All Campaigns</h4>
                        <div class='table-responsive'>
                            <table id='myTable' class='table table-bordered table-striped'>
                                <thead style='background-color:#2e8b57; color:white;'>
                                    <tr>
                                        <th>Action</th>
                                        <th>Sr.No</th>
                                        <th>Image</th>
                                        <th>Title</th>
                                        <th>Description</th>
                                        <th>Date</th>
                                        <th>Requirement</th>
                                        <th>Quantity</th>
                                        <th>Price (₹)</th>
                                        <th>Status</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {tr_html if tr_html else "<tr><td colspan='10' style='text-align:center;'>No campaigns found</td></tr>"}
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
""")

import footer
