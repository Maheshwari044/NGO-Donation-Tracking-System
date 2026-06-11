#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

print("Content-Type: text/html; charset=utf-8\n")

form = cgi.FieldStorage()
PackageID = form.getvalue("id")

if not PackageID:
    print("<h3 class='text-danger'>Package ID missing!</h3>")
    exit()

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()

try:
    mycursor.execute("DELETE FROM packagemaster WHERE id=%s", (PackageID,))
    mydb.commit()
    print(f'''
    <script>
        alert("Package Deleted Successfully!");
        window.location.href="PackageList.py";
    </script>
    ''')
except mysql.connector.Error as err:
    print(f"<h3 class='text-danger'>Database Error: {err}</h3>")
finally:
    mycursor.close()
    mydb.close()
