#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

print("Content-Type: text/html; charset=utf-8\n")

form = cgi.FieldStorage()
record_id = form.getvalue("id")

if not record_id:
    print("<script>alert('Invalid request!'); location.href='SpecialDonationDonarList.py';</script>")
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

# Delete query
query = "DELETE FROM SpecialDonationDonor WHERE id=%s"
mycursor.execute(query, (record_id,))
mydb.commit()

print("<script>alert('Record deleted successfully!'); location.href='SpecialDonationDonarList.py';</script>")
