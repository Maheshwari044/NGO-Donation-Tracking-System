#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb
import mysql.connector
import sys
import html

sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

print("Content-Type: text/html; charset=utf-8")
print()  # Separate headers from body

# ---------- Get Form Data ----------
form = cgi.FieldStorage()

def get_form_value(field):
    """Get and sanitize form value"""
    value = form.getvalue(field)
    if value:
        return html.escape(value.strip())
    return None

ProjectID = get_form_value("ProjectID")
PackageName = get_form_value("PackageName")
ItemName = get_form_value("ItemName")
Quantity = get_form_value("Quantity")
Price = get_form_value("Price")
Status = get_form_value("Status")
Description = get_form_value("Description") or ""

# ---------- Validate Required Fields ----------
required_fields = [ProjectID, PackageName, ItemName, Quantity, Price, Status]
if not all(required_fields):
    print("""
    <script>
    alert("❌ All required fields must be filled!");
    window.history.back();
    </script>
    """)
    sys.exit()

# ---------- Validate Numeric Fields ----------
try:
    Quantity = int(Quantity)
    Price = float(Price)
except (ValueError, TypeError):
    print("""
    <script>
    alert("❌ Invalid numeric input! Please enter valid numbers.");
    window.history.back();
    </script>
    """)
    sys.exit()

# ---------- Insert into Database ----------
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo",
        ssl_disabled=True
    )
    mycursor = mydb.cursor()

    query = """
    INSERT INTO packagemaster
    (ProjectID, PackageName, ItemName, Quantity, Price,  Status, Description)
    VALUES ( %s, %s, %s, %s, %s, %s, %s)
    """

    values = (ProjectID, PackageName, ItemName, Quantity, Price, Status, Description)
    mycursor.execute(query, values)
    mydb.commit()

    print(f"""
    <script>
    alert("✅ Package '{PackageName}' added successfully!");
    window.location.href = "PackageList.py";
    </script>
    """)

except mysql.connector.Error as err:
    print(f"""
    <script>
    alert("❌ Database Error: {err}");
    window.history.back();
    </script>
    """)

finally:
    if 'mycursor' in locals():
        mycursor.close()
    if 'mydb' in locals():
        mydb.close()
