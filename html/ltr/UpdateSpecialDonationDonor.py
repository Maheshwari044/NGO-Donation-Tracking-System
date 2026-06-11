#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

print("Content-Type: text/html; charset=utf-8\n")

form = cgi.FieldStorage()
record_id = form.getvalue("id")
DonorID = form.getvalue("DonorID")
Amount = form.getvalue("Amount")
PaymentMode = form.getvalue("PaymentMode")
PaymentDate = form.getvalue("PaymentDate")

if not all([record_id, DonorID, Amount, PaymentMode, PaymentDate]):
    print("<script>alert('All fields are required!'); location.href='SpecialDonationdonarList.py';</script>")
    exit()

# DB connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True
)
mycursor = mydb.cursor()

# Update query
query = """
UPDATE SpecialDonationDonor 
SET DonorID=%s, Amount=%s, PaymentMode=%s, PaymentDate=%s 
WHERE id=%s
"""
mycursor.execute(query, (DonorID, Amount, PaymentMode, PaymentDate, record_id))
mydb.commit()

print("<script>alert('Record Updated Successfully!'); location.href='SpecialDonationdonarList.py';</script>")
