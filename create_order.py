#!C:\Python310\python.exe
import razorpay
import json
import cgitb
print("Content-Type: application/json\n")

cgitb.enable()

# Initialize client
client = razorpay.Client(auth=("rzp_test_RaSuah13rpazyr", "zGXrIdB77mP15aTmadTBzRKA"))


# Create order (amount in paise)
order = client.order.create({
    "amount": 10000,  # ₹100 = 10000 paise
    "currency": "INR",
    "payment_capture": 1
})

# Return order details to frontend
print(json.dumps(order))
