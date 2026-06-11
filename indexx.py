#!C:\Python310\python.exe
import cgi, cgitb, os
cgitb.enable()
print("Content-Type: text/html\n")
print('''
<html>
    <head>
        <title>Razorpay Test Checkout</title>
        <script src="https://checkout.razorpay.com/v1/checkout.js"></script>
    </head>
    <body>
        <h2>Demo Payment - Razorpay Test Mode</h2>
        <button id="rzp-button">Pay 100</button>

        <script>
            document.getElementById("rzp-button").onclick = async function (e) {
                // Fetch order_id from backend (Python CGI)
                const res = await fetch("create_order.py");
                const data = await res.json();

                var options = {
                    key: "rzp_test_RaSuah13rpazyr", // your test key_id
                    amount: data.amount,
                    currency: "INR",
                    name: "NGO Payment",
                    description: "Test Transaction",
                    order_id: data.id,
                    handler: function (response) {
                        alert("Payment Successful! Payment ID: " + response.razorpay_payment_id);
                    },
                    theme: { color: "#3399cc" },
                };
                var rzp1 = new Razorpay(options);
                rzp1.open();
                e.preventDefault();
            };
        </script>
    </body>
</html>

''')
