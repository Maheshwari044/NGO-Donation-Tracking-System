#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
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

# --- Delete Query ---
query = "DELETE FROM donationmaster WHERE id=%s"
mycursor.execute(query, (id,))
mydb.commit()

print("""
<script>
    alert('Donation deleted successfully!');
    window.location.href = 'DonationMList.py';
</script>
""")
