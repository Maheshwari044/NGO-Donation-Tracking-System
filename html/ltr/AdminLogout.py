#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import http.cookies
print("Content-Type:text/html\n")

cookie = http.cookies.SimpleCookie()
cookie["admin_id"] = ""
cookie["admin_id"]["expires"] = "Thu, 01 Jan 1970 00:00:00 GMT"
print(cookie.output())

print("""
<html><body style='text-align:center;padding:50px;background:#f9f9f9;font-family:Arial;'>
    <script>alert('Logged out successfully!');window.location.href='AdminLogin.py';</script>
</body></html>
""")
