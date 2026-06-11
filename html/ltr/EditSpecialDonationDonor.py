#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header

print("Content-Type: text/html; charset=utf-8\n")

form = cgi.FieldStorage()
record_id = form.getvalue("id")

if not record_id:
    print("<h3 class='text-danger text-center'>Error: Missing Record ID</h3>")
    exit()

# DB connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True
)
mycursor = mydb.cursor(dictionary=True)

# Fetch record
mycursor.execute("SELECT * FROM SpecialDonationDonor WHERE id=%s", (record_id,))
record = mycursor.fetchone()

if not record:
    print("<h3 class='text-danger text-center'>Error: Record Not Found</h3>")
    exit()

# Fetch donors for dropdown
mycursor.execute("SELECT id, DonorName FROM DonorMaster ORDER BY DonorName")
donors = mycursor.fetchall()
donor_options = ""
for d in donors:
    selected = "selected" if d['id'] == record['DonorID'] else ""
    donor_options += f'<option value="{d["id"]}" {selected}>{d["DonorName"]}</option>'

# Form HTML
print(f"""
<div class="container mt-5">
    <div class="card shadow-sm">
        <div class="card-header bg-primary text-white">
            <h4 class="mb-0">Edit Special Donation Donor</h4>
        </div>
        <div class="card-body">
            <form action="UpdateSpecialDonationDonor.py" method="POST">
                <input type="hidden" name="id" value="{record['id']}">

                <div class="mb-3">
                    <label for="DonorID" class="form-label">Select Donor Name</label>
                    <select class="form-select" id="DonorID" name="DonorID" required>
                        <option value="">-- Select Donor --</option>
                        {donor_options}
                    </select>
                </div>

                <div class="mb-3">
                    <label for="Amount" class="form-label">Amount</label>
                    <input type="number" class="form-control" id="Amount" name="Amount" step="0.01" value="{record['Amount']}" required>
                </div>

                <div class="mb-3">
                    <label for="PaymentMode" class="form-label">Payment Mode</label>
                    <select class="form-select" id="PaymentMode" name="PaymentMode" required>
                        <option value="">Select Payment Mode</option>
                        <option value="Cash" {"selected" if record['PaymentMode']=="Cash" else ""}>Cash</option>
                        <option value="Online" {"selected" if record['PaymentMode']=="Online" else ""}>Online</option>
                        <option value="Cheque" {"selected" if record['PaymentMode']=="Cheque" else ""}>Cheque</option>
                    </select>
                </div>

                <div class="mb-3">
                    <label for="PaymentDate" class="form-label">Payment Date</label>
                    <input type="date" class="form-control" id="PaymentDate" name="PaymentDate" value="{record['PaymentDate']}" required>
                </div>

                <button type="submit" class="btn btn-success">Update</button>
            </form>
        </div>
    </div>
</div>
""")

import footer
