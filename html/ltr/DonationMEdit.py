#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
import header
cgitb.enable()
print("Content-Type:text/html\n")

form = cgi.FieldStorage()
id = form.getvalue("id")

# --- DB Connection ---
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

# --- Fetch Record ---
query = "SELECT * FROM donationmaster WHERE id=%s"
mycursor.execute(query, (id,))
data = mycursor.fetchone()

if not data:
    print("<h3 style='color:red;'>Donation record not found!</h3>")
else:
    print(f"""
    <html>
    <head><title>Edit Donation</title></head>
    <body>
    <div class="page-wrapper" style="margin-left:230px; margin-top:70px;">
        <div class="container-fluid">
            <div class="card" style="padding:20px; background:#fff; box-shadow:0 0 10px rgba(0,0,0,0.1);">
                <h3 style="color:#1976d2; text-align:center;">Edit Donation</h3>
                <form action="DonationMUpdate.py" method="post" style="width:70%; margin:0 auto; font-size:16px;">
                    <input type="hidden" name="id" value="{data[0]}">

                     <label>Sr No:</label><br>
                    <input type="text" name="id" value="{id}" readonly style="width:100%;padding:8px;margin-bottom:10px; background:#f5f5f5; color:#555;""><br>
                    
                    <label>Donor Name:</label>
                    <input type="text" name="UserName" value="{data[1]}" style="width:100%; padding:8px; margin-bottom:10px;"><br>

                    <label>Project Name:</label>
                    <input type="text" name="ProjectName" value="{data[2]}" style="width:100%; padding:8px; margin-bottom:10px;"><br>

                    <label>Package Name:</label>
                    <input type="text" name="PackageName" value="{data[3]}" style="width:100%; padding:8px; margin-bottom:10px;"><br>

                    <label>Amount:</label>
                    <input type="text" name="Amount" value="{data[4]}" style="width:100%; padding:8px; margin-bottom:10px;"><br>

                    <label>Payment Status:</label>
                    <input type="text" name="PaymentStatus" value="{data[5]}" style="width:100%; padding:8px; margin-bottom:10px;"><br>

                    <label>Payment Mode:</label>
                    <input type="text" name="PaymentMode" value="{data[6]}" style="width:100%; padding:8px; margin-bottom:10px;"><br>

                    <label>Payment Date:</label>
                    <input type="date" name="PaymentDate" value="{data[7]}" style="width:100%; padding:8px; margin-bottom:10px;"><br>

                    <div style="text-align:center;">
                        <input type="submit" value="Update Donation" 
                            style="background:#1976d2; color:#fff; padding:10px 20px; border:none; border-radius:5px; cursor:pointer;">
                        <a href="DonationMList.py" 
                            style="margin-left:10px; color:#1976d2; text-decoration:none; font-weight:600;">Back</a>
                    </div>
                </form>
            </div>
        </div>
    </div>
    </body>
    </html>
    """)
import footer
