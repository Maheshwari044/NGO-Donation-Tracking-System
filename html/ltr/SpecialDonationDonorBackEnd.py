#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
import sys
cgitb.enable()

sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type: text/html; charset=utf-8\n")

form = cgi.FieldStorage()

# ---------- Get form data ----------
DonorID = form.getvalue("DonorID")
Amount = form.getvalue("Amount")
PaymentMode = form.getvalue("PaymentMode")
PaymentDate = form.getvalue("PaymentDate")

# ---------- Validate ----------
if not DonorID or not Amount or not PaymentMode or not PaymentDate:
    print("""
        <script>
            alert("Error: All fields are required!");
            window.history.back();
        </script>
    """)
    exit()

# ---------- DB Connection ----------
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True
)
mycursor = mydb.cursor()

# ---------- Insert into SpecialDonationDonor ----------
# Make sure you have a table like this:
# CREATE TABLE SpecialDonationDonor (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     DonorID INT NOT NULL,
#     Amount DECIMAL(10,2) NOT NULL,
#     PaymentMode VARCHAR(50) NOT NULL,
#     PaymentDate DATE NOT NULL,
#     CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#     FOREIGN KEY (DonorID) REFERENCES DonorMaster(id)
# );

query = """
    INSERT INTO SpecialDonationDonor (DonorID, Amount, PaymentMode, PaymentDate)
    VALUES (%s, %s, %s, %s)
"""
values = (DonorID, Amount, PaymentMode, PaymentDate)

try:
    mycursor.execute(query, values)
    mydb.commit()
    print("""
        <script>
            alert("Special Donation Donor added successfully!");
            window.location.href = "SpecialDonationdonarList.py";  // redirect back to form
        </script>
    """)
except mysql.connector.Error as err:
    print(f"""
        <script>
            alert("Database Error: {err}");
            window.history.back();
        </script>
    """)
finally:
    mycursor.close()
    mydb.close()
