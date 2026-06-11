#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header
print("Content-Type:text/html\n")

# --- Connect Database ---
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor(dictionary=True)

# --- Fetch donors, projects, and packages ---
mycursor.execute("SELECT DonorName FROM donormaster")
donors = mycursor.fetchall()

mycursor.execute("SELECT ProjectTitle FROM projectmaster")
projects = mycursor.fetchall()

mycursor.execute("SELECT PackageName FROM packagemaster")
packages = mycursor.fetchall()

# --- HTML Form ---
print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Donation Master Form</title>
<style>
body {
  font-family: 'Poppins', sans-serif;
  background: linear-gradient(135deg, #e3f2fd, #fce4ec);
  padding: 30px;
}
.container {
  width: 70%;
  margin: 30px auto;
  background: #fff;
  padding: 40px 60px;
  border-radius: 15px;
  box-shadow: 0 6px 20px rgba(0,0,0,0.15);
}
h2 {
  text-align: center;
  color: #1976d2;
  margin-bottom: 25px;
}
label {
  font-weight: 600;
  margin-top: 10px;
  display: block;
}
input, select {
  width: 100%;
  padding: 10px;
  margin-top: 6px;
  border: 1px solid #ccc;
  border-radius: 8px;
  font-size: 15px;
}
button {
  margin-top: 20px;
  background: #1976d2;
  color: #fff;
  padding: 12px 25px;
  border: none;
  border-radius: 8px;
  font-size: 16px;
  cursor: pointer;
}
button:hover {
  background: #0d47a1;
}
</style>
</head>
<body>
<div class="container">
<h2>Donation Master Entry</h2>

<form method="post" action="DonationMBackend.py">
""")

# --- Donor dropdown ---
print("<label>Donor Name:</label>")
print("<select name='UserName' required>")
print("<option value=''>Select Donor</option>")
for d in donors:
    print(f"<option value='{d['DonorName']}'>{d['DonorName']}</option>")
print("</select>")

# --- Project dropdown ---
print("<label>Project Name:</label>")
print("<select name='ProjectName' required>")
print("<option value=''>Select Project</option>")
for p in projects:
    print(f"<option value='{p['ProjectTitle']}'>{p['ProjectTitle']}</option>")
print("</select>")

# --- Package dropdown ---
print("<label>Package Name:</label>")
print("<select name='PackageName' required>")
print("<option value=''>Select Package</option>")
for pkg in packages:
    print(f"<option value='{pkg['PackageName']}'>{pkg['PackageName']}</option>")
print("</select>")

# --- Other fields ---
print("""
<label>Amount:</label>
<input type="number" step="0.01" name="Amount" placeholder="Enter Amount" required>

<label>Payment Status:</label>
<select name="PaymentStatus" required>
  <option value="">Select Status</option>
  <option value="Paid">Paid</option>
  <option value="Pending">Pending</option>
</select>

<label>Payment Mode:</label>
<select name="PaymentMode" required>
  <option value="">Select Mode</option>
  <option value="Online">Online</option>
  <option value="Cash">Cash</option>
  <option value="Cheque">Cheque</option>
</select>

<label>Payment Date:</label>
<input type="date" name="PaymentDate" required>

<button type="submit">Submit Donation</button>
</form>
</div>
</body>
</html>
""")
import footer
