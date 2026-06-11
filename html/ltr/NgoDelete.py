#!C:/Python310/python.exe
import cgi      # html support
import cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
# print(form)
empid=form.getvalue("empid")
# print(empid)
import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor() 
query=f"""delete from NgoMaster where id={empid}"""  # SQL query to delete employee
# print(query)
mycursor.execute(query) # execute the query
mydb.commit() # commit the changes to the database
print(f'''
    <script>alert(" NgoList Delete Successfully!");
    location.href="NgoList.py";
    </script>''')
