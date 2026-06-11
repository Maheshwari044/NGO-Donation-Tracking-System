#!C:/Python310/python.exe
import cgi, cgitb, mysql.connector, os, shutil
cgitb.enable()

print("Content-Type:text/html; charset=utf-8\n")

form = cgi.FieldStorage()
user_id = form.getvalue("user_id")

if not user_id:
    print("<p>Please login to update your account.</p>")
    exit()

fullname = form.getvalue("FullName")
phone = form.getvalue("PhoneNumber")
email = form.getvalue("Email")
dob = form.getvalue("dob")
address = form.getvalue("Address")

# Handle profile image upload
filename = None
allowed_extensions = ['.jpg', '.jpeg', '.png', '.gif']

if 'profile_image' in form:
    profile_file = form['profile_image']
    if profile_file.filename:
        ext = os.path.splitext(profile_file.filename)[1].lower()
        if ext in allowed_extensions:
            file_dir = os.path.join("html/ltr/upload/Profile", str(user_id))
            os.makedirs(file_dir, exist_ok=True)
            filename = os.path.basename(profile_file.filename)
            file_path = os.path.join(file_dir, filename)
            with open(file_path, 'wb') as f:
                shutil.copyfileobj(profile_file.file, f)
        else:
            print(f"<script>alert('Invalid file type: {ext}. Only jpg, jpeg, png, gif allowed'); window.history.back();</script>")
            exit()

try:
    mydb = mysql.connector.connect(host="localhost", user="root", password="", database="ngo")
    cursor = mydb.cursor()

    if filename:
        query = """
            UPDATE registration 
            SET FullName=%s, PhoneNumber=%s, Email=%s, dob=%s, Address=%s, ProfileImage=%s
            WHERE id=%s
        """
        values = (fullname, phone, email, dob, address, filename, user_id)
    else:
        query = """
            UPDATE registration 
            SET FullName=%s, PhoneNumber=%s, Email=%s, dob=%s, Address=%s
            WHERE id=%s
        """
        values = (fullname, phone, email, dob, address, user_id)

    cursor.execute(query, values)
    mydb.commit()

    print(f"""
    <script>
        alert("Profile updated successfully!");
        window.location.href = 'Profile.py?user_id={user_id}';
    </script>
    """)
except Exception as e:
    print(f"<h3 style='color:red;'>Database Error: {e}</h3>")
finally:
    cursor.close()
    mydb.close()