#!C:/Python310/python.exe
import cgi #html support #
import cgitb # error html #  #sglya code chuk- internal server error # page not found
import mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable() # browsewe chya error ethun dakv
print("Content-Type:text/html\n")
form=cgi.FieldStorage()
#print(form)
pid=form.getvalue("pid")
#print(pid)
mydb = mysql.connector.connect(
    host="localhost",  # IMPORTANT: use IP, not 'localhost'
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,  # disables SSL completely (recommended for local dev)
    use_pure=True
)
mycursor=mydb.cursor()
query=f"""delete from donormaster where id={pid}"""
#print(query)
mycursor.execute(query)
mydb.commit()
print(f'''
    <script>alert(" Donor delete Successfully!");
    location.href="DonorMList.py";
    </script>''')