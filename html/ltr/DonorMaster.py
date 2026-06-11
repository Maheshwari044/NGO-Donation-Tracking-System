#!C:/Python310/python.exe
import cgi
import cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header

#print("Content-Type:text/html\n")

print("""
<!DOCTYPE html>
<html lang='en'>
<head>
<meta charset='UTF-8'>
<meta name='viewport' content='width=device-width, initial-scale=1.0'>
<title>Donor Registration</title>
</head>
<body style="font-family:Poppins, sans-serif; margin:0; background:linear-gradient(135deg,#e3f2fd,#fce4ec);">


<br><br><br>
<!-- FORM CONTAINER -->
<div style="width:70%; margin:40px auto 80px auto; background:#fff; padding:40px 60px; border-radius:15px; box-shadow:0 6px 20px rgba(0,0,0,0.15);">
  <h1 style="text-align:center; color:#1976d2; margin-bottom:30px; font-size:28px;">Donor Registration Form</h1>

  <form action="DonorMBackend.py" method="post" enctype="multipart/form-data">

    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Donor Name</label>
      <input type="text" name="DonorName" id="DonorName" required 
             style="padding:10px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%;">
    </div>

    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Email</label>
      <input type="email" name="Email" id="Email" required 
             style="padding:10px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%;">
    </div>

    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Phone No</label>
      <input type="text" name="PhoneNo" id="PhoneNo" maxlength="20" required 
             style="padding:10px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%;">
    </div>

    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Date of Birth</label>
      <input type="date" name="DateofBirth" id="DateofBirth" required 
             style="padding:10px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%;">
    </div>

    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Address</label>
      <textarea name="Address" id="Address" rows="2" required 
                style="padding:10px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%; resize:none;"></textarea>
    </div>

    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Password</label>
      <input type="password" name="Password" id="Password" required 
             style="padding:10px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%;">
    </div>

    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Profile Picture</label>
      <input type="file" name="ProfilePicture" id="ProfilePicture" accept="image/*" 
             style="padding:6px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%;">
    </div>

    <button type="submit"
      style="background:#1976d2; color:white; padding:12px 25px; border:none; border-radius:8px; font-size:16px; 
             font-weight:600; cursor:pointer; display:block; margin:25px auto 0; transition:background 0.3s;">
      Register Donor
    </button>

  </form>
</div>



</body>
</html>
""")
import footer
