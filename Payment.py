#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb, mysql.connector, razorpay, json
cgitb.enable()

print("Content-Type:text/html\n")

form = cgi.FieldStorage()
uid = form.getvalue("uid")
pid = form.getvalue("pid")
package_name = form.getvalue("package")
amount = form.getvalue("amount")

if not (pid and package_name and amount):
    print("<script>alert('Missing form data!'); window.history.back();</script>")
    exit()

# ✅ DB connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo"
)
cur = mydb.cursor()
cur.execute("SELECT ProjectTitle FROM projectmaster WHERE id=%s", (pid,))
project = cur.fetchone()
project_name = project[0] if project else "NGO Project"

# ✅ Razorpay client
client = razorpay.Client(auth=("rzp_test_RaSuah13rpazyr", "zGXrIdB77mP15aTmadTBzRKA"))
order = client.order.create({
    "amount": int(amount) * 100,
    "currency": "INR",
    "payment_capture": 1
})
order_id = order['id']

# ✅ HTML Output
print(f"""
<html>
<head>
<title>Processing Payment...</title>
<script src="https://checkout.razorpay.com/v1/checkout.js"></script>
</head>
<body>
    <h3 style='text-align:center;'>Please wait, redirecting to Razorpay...</h3>
    <script>
        var options = {{
            "key": "rzp_test_RaSuah13rpazyr",
            "amount": "{int(amount)*100}",
            "currency": "INR",
            "name": "NGO Donation",
            "description": "Donation for {project_name}",
            "order_id": "{order_id}",
            "handler": function (response) {{
                fetch('verify_payment.py', {{
                    method: 'POST',
                    headers: {{'Content-Type': 'application/x-www-form-urlencoded'}},
                    body: "uid={uid}&pid={pid}&package={package_name}&amount={amount}&payment_id=" + response.razorpay_payment_id
                }})
                .then(res => res.text())
                .then(data => {{
                    alert('Payment Successful!');
                    window.location.href = "ProjectDetails.py?uid={uid}&&pid={pid}";
                }});
            }},
            "theme": {{ "color": "#2e8b57" }}
        }};
        var rzp = new Razorpay(options);
        rzp.open();
    </script>
</body>
</html>
""")
