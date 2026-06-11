#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi
import cgitb
import mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

print("Content-Type: text/html; charset=utf-8\n")

form = cgi.FieldStorage()
package_id = form.getvalue("id")
ProjectID = form.getvalue("ProjectID")
PackageName = form.getvalue("PackageName")
ItemName = form.getvalue("ItemName")
Quantity = form.getvalue("Quantity")
Price = form.getvalue("Price")
Status = form.getvalue("Status")
Description = form.getvalue("Description")

# ---------- Validation ----------
errors = []
if not ProjectID: errors.append("Project not selected.")
if not PackageName: errors.append("Package name missing.")
if not ItemName: errors.append("Item name missing.")
if not Quantity or int(Quantity) <= 0: errors.append("Invalid quantity.")
if not Price or float(Price) <= 0: errors.append("Invalid price.")
if not Status: errors.append("Status not selected.")

if errors:
    print(f"""
    <div class='container mt-5'>
        <div class='alert alert-danger'>
            <h5>⚠️ Validation Error:</h5>
            <ul>{"".join(f"<li>{e}</li>" for e in errors)}</ul>
            <a href='javascript:history.back()' class='btn btn-primary mt-2'>Go Back</a>
        </div>
    </div>
    """)
    sys.exit()

# ---------- Database Connection ----------
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo",
        ssl_disabled=True,
        use_pure=True
    )
    mycursor = mydb.cursor()

    sql = """
    UPDATE packagemaster
    SET ProjectID=%s, PackageName=%s, ItemName=%s, Quantity=%s, Price=%s, 
        Status=%s, Description=%s
    WHERE id=%s
    """
    val = (ProjectID, PackageName, ItemName, Quantity, Price, Status, Description, package_id)

    mycursor.execute(sql, val)
    mydb.commit()

    print("""
    <script>
        alert("✅ Package Updated Successfully!");
        window.location.href = "PackageList.py";
    </script>
    """)

except mysql.connector.Error as err:
    print(f"""
    <div class='alert alert-danger mt-5 text-center'>
        <h4>❌ Database Error</h4>
        <p>{err}</p>
    </div>
    """)

finally:
    if 'mycursor' in locals():
        mycursor.close()
    if 'mydb' in locals():
        mydb.close()
