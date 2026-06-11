#!C:/Python310/python.exe
import http.cookies
import os

print("Content-Type:text/html\n")

cookie = http.cookies.SimpleCookie(os.environ.get("HTTP_COOKIE"))
username = cookie.get("username")

if not username:
    print("""
        <script>
            alert("Please login first!");
            window.location.href = 'AdminLogin.py';
        </script>
    """)
    exit()
 