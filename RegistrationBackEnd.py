#!C:/Python310/python.exe
import sys
import cgi, cgitb, mysql.connector, hashlib
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()

# Get form data safely
FullName = form.getvalue("FullName", "").strip()
PhoneNumber = form.getvalue("PhoneNumber", "").strip()
Email = form.getvalue("Email", "").strip()
Password = form.getvalue("Password", "").strip()
dob = form.getvalue("dob", "").strip()
Address = form.getvalue("Address", "").strip()

# Validate required fields
if not all([FullName, PhoneNumber, Email, Password, dob, Address]):
    print("""
    <script>
        alert("⚠ Please fill all required fields!");
        window.location.href="Registration.py";
    </script>
    """)
    sys.exit()

try:
    # Connect to DB
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo",
        ssl_disabled=True
    )
    cursor = mydb.cursor()

    # Check if already registered
    cursor.execute("SELECT id FROM registration WHERE Email=%s OR PhoneNumber=%s", (Email, PhoneNumber))
    exists = cursor.fetchone()

    if exists:
        print("""
        <script>
            alert("⚠ This Email or Phone Number is already registered!");
            window.location.href="Registration.py";
        </script>
        """)
        cursor.close()
        mydb.close()
        sys.exit()

    # Hash password (for security)
    hashed_password = hashlib.sha256(Password.encode()).hexdigest()

    # Insert new record
    cursor.execute("""
        INSERT INTO registration (FullName, PhoneNumber, Email, Password, dob, Address)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (FullName, PhoneNumber, Email, hashed_password, dob, Address))

    mydb.commit()
    cursor.close()
    mydb.close()

    print("""
    <script>
        alert("✅ Registration successful! Please login to continue.");
        window.location.href="Login.py";
    </script>
    """)

except Exception as e:
    print(f"<h3 style='color:red;'>Database Error: {str(e)}</h3>")
