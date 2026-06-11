#!C:/Python310/python.exe
import cgi
import cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()

print("Content-Type:text/html\n")

print("""
<!DOCTYPE html>
<html>
<head>
    <title>Admin Change Password</title>
    <meta charset="utf-8">
</head>
<body style="font-family:Arial;background:#eef2f3;display:flex;justify-content:center;align-items:center;height:100vh;">
    <form action="AdminChangePasswordBackend.py" method="post" style="background:#fff;padding:30px;border-radius:15px;box-shadow:0 0 10px gray;width:350px;">
        <h2 style="text-align:center;color:#333;">Change Password</h2>
        <label style="font-weight:bold;">Email:</label><br>
        <input type="email" name="Email" required style="width:100%;padding:8px;margin:6px 0;border-radius:6px;border:1px solid #ccc;"><br>
        
        <label style="font-weight:bold;">Old Password:</label><br>
        <input type="password" name="OldPassword" required style="width:100%;padding:8px;margin:6px 0;border-radius:6px;border:1px solid #ccc;"><br>
        
        <label style="font-weight:bold;">New Password:</label><br>
        <input type="password" name="NewPassword" required style="width:100%;padding:8px;margin:6px 0;border-radius:6px;border:1px solid #ccc;"><br>
        
        <label style="font-weight:bold;">Confirm Password:</label><br>
        <input type="password" name="ConfirmPassword" required style="width:100%;padding:8px;margin:6px 0;border-radius:6px;border:1px solid #ccc;"><br>
        
        <input type="submit" value="Update Password" style="background:#4CAF50;color:white;padding:10px;width:100%;border:none;border-radius:6px;cursor:pointer;">
    </form>
</body>
</html>
""")      
