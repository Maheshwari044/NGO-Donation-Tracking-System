#!C:/Python310/python.exe
import cgi 
import cgitb, sys
sys.stdout.reconfigure(encoding='utf-8') 
cgitb.enable() 
import mysql.connector

print("Content-Type:text/html\n")

form = cgi.FieldStorage()
PhoneNo = form.getvalue("PhoneNo")
Password = form.getvalue("Password")

# DB connection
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
query = f"""SELECT * FROM admin_login WHERE PhoneNo='{PhoneNo}' AND Password='{Password}'"""
mycursor.execute(query)
myresult = mycursor.fetchone()

if myresult:
    user_id = myresult[0]
    photo = myresult[5]  
    user_Name = myresult[1]
    email = myresult[2]

    print(f'''
    <script>
        // Clear previous storage
        localStorage.clear();

        // Save user info
        localStorage.setItem("id", "{user_id}");
        localStorage.setItem("FullName", "{user_Name}");
        localStorage.setItem("Email", "{email}");
        localStorage.setItem("Photo", "{photo}");


        alert("Login Successfully!");
        location.href="DonorMaster.py";
    </script>
    ''')

print(photo)    
