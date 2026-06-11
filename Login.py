#!C:/Python310/python.exe
import cgi
import header
import sys
sys.stdout.reconfigure(encoding='utf-8')
#print("Content-Type:text/html; charset=utf-8\n")
print("""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Login</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
""")


# Login form
print("""
<form class="p-4 bg-white rounded shadow" style="width: 800px; margin:50px auto;" action="LoginBackend.py" method="POST">
<h3 class="text-center mb-4">Login</h3>
<div class="mb-3">
<label class="form-label">Phone Number</label>
<input type="text" class="form-control" name="PhoneNumber">
</div>
<div class="mb-3">
<label class="form-label">Password</label>
<input type="password" class="form-control" name="Password">
</div>                       
<button type="submit" class="btn btn-primary w-100">Submit</button>
</form>
""")

