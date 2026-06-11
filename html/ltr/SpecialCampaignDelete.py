#!C:/Python310/python.exe
import cgi      # html support
import cgitb,  sys

# ✅ Ensure proper UTF-8 encoding
sys.stdout.reconfigure(encoding='utf-8')    #error html
cgitb.enable()
print("Content-Type:text/html\n") #use as value of p tag and read html tags
form=cgi.FieldStorage()  # Get the form data form input type 
# print(form)   # Print the form data
empid=form.getvalue("empid")  # Get the value of empid from form
# print(empid)  # Print the empid value
import mysql.connector  # Import mysql connector to connect to the database
mydb = mysql.connector.connect(
    host="localhost",  # IMPORTANT: use IP, not 'localhost'
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,  # disables SSL completely (recommended for local dev)
    use_pure=True
)
mycursor = mydb.cursor() 
query=f"""delete from campaign where id={empid}"""  # SQL query to delete employee
# print(query)
mycursor.execute(query) # execute the query
mydb.commit() # commit the changes to the database
print(f'''
    <script>alert(" SpecialCampaign Delete Successfully!");
    location.href="SpecialCampaignList.py";
    </script>''') 