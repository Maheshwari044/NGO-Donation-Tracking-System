#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header

print("Content-Type: text/html; charset=utf-8\n")

# ---------- DB connection ----------
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True
)
mycursor = mydb.cursor(dictionary=True)
# ---------- Fetch Donor Names ----------
mycursor.execute("SELECT id, DonorName FROM DonorMaster ORDER BY DonorName")
donors = mycursor.fetchall()
donor_options = "".join([f'<option value="{d["id"]}">{d["DonorName"]}</option>' for d in donors])

# ---------- Form HTML ----------
print(f"""
<div class="container mt-5">
    <div class="card shadow-sm">
        <div class="card-header bg-primary text-white">
            <h4 class="mb-0">Special Donation Donor Form</h4>
        </div>
        <div class="card-body">
            <form action="SpecialDonationDonorBackEnd.py" method="POST">

                <div class="mb-3">
                    <label for="DonorID" class="form-label">Select Donor Name</label>
                    <select class="form-select" id="DonorID" name="DonorID" required>
                        <option value="">-- Select Donor --</option>
                        {donor_options}
                    </select>
                </div>

                <div class="mb-3">
                    <label for="Amount" class="form-label">Amount</label>
                    <input type="number" class="form-control" id="Amount" name="Amount" placeholder="Enter Amount" step="0.01" required>
                </div>

                <div class="mb-3">
                    <label for="PaymentMode" class="form-label">Payment Mode</label>
                    <select class="form-select" id="PaymentMode" name="PaymentMode" required>
                        <option value="">Select Payment Mode</option>
                        <option value="Cash">Cash</option>
                        <option value="Online">Online</option>
                        <option value="Cheque">Cheque</option>
                    </select>
                </div>

                <div class="mb-3">
                    <label for="PaymentDate" class="form-label">Payment Date</label>
                    <input type="date" class="form-control" id="PaymentDate" name="PaymentDate" required>
                </div>

                <button type="submit" class="btn btn-success">Submit</button>
            </form>
        </div>
    </div>
</div>
""")

import footer
