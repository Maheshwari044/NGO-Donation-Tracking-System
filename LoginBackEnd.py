#!C:/Python310/python.exe
import sys
sys.stdout.reconfigure(encoding='utf-8')
import cgi, cgitb, mysql.connector
cgitb.enable()

#print("Content-Type:text/html; charset=utf-8\n")
 
form = cgi.FieldStorage()
PhoneNumber = form.getvalue("PhoneNumber")
Password = form.getvalue("Password")

if not PhoneNumber or not Password:
    print("""
    <script>
        alert("Please enter both Phone Number and Password!");
        window.location.href="Login.py";
    </script>
    """)
    exit()

try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo",
        ssl_disabled=True
    )
    cursor = mydb.cursor(dictionary=True)
    cursor.execute("SELECT * FROM registration WHERE PhoneNumber=%s AND Password=%s", (PhoneNumber, Password))
    user = cursor.fetchone()

    if user:
        # ✅ Save all user info + profile image in localStorage
        print(f"""
<script>
    localStorage.setItem('uid', '{user['id']}');
    localStorage.setItem('FirstName', '{user['FullName']}');
    localStorage.setItem('PhoneNumber', '{user['PhoneNumber']}');
    localStorage.setItem('Email', '{user['Email']}');
    localStorage.setItem('dob', '{user['dob']}');
    localStorage.setItem('Address', '{user['Address']}');
    localStorage.setItem('profile_image', '{user.get('ProfileImage', 'default.png')}');
    
    alert("Login Successful! Welcome {user['FullName']}");
    window.location.href = "project.py?uid={user['id']}";
</script>
""")

    else:
        print("""
        <script>
            alert("Invalid Phone Number or Password!");
            window.location.href="Login.py";
        </script>
        """)

    cursor.close()
    mydb.close()
except Exception as e:
    print(f"<h3 style='color:red;'>Database Error: {str(e)}</h3>")
 