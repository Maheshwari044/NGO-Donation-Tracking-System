#!C:/Python310/python.exe
import cgi
import cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header

print("""
<!DOCTYPE html>
<html lang='en'>
<head>
<meta charset='UTF-8'>
<meta name='viewport' content='width=device-width, initial-scale=1.0'>
<title>Project Registration</title>
</head>
<body style="font-family:Poppins, sans-serif; margin:0; background:linear-gradient(135deg,#e3f2fd,#fce4ec);">

<br><br><br>
<!-- FORM CONTAINER -->
<div style="width:70%; margin:40px auto 80px auto; background:#fff; padding:40px 60px; border-radius:15px; box-shadow:0 6px 20px rgba(0,0,0,0.15);">
  <h1 style="text-align:center; color:#1976d2; margin-bottom:30px; font-size:28px;">Project Registration Form</h1>

  <form action="ProjectMBackend.py" method="post" enctype="multipart/form-data">

    <!-- Project Title -->
    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Project Title</label>
      <input type="text" name="ProjectTitle" id="ProjectTitle" required 
             style="padding:10px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%;">
    </div>

    <!-- Project Description -->
    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Description</label>
      <textarea name="Description" id="Description" rows="4" required 
                style="padding:10px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%; resize:none;"></textarea>
    </div>

    <!-- Project Image -->
    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Project Image</label>
      <input type="file" name="ProjectImage" id="ProjectImage" accept="image/*" 
             style="padding:6px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%;">
    </div>

    <!-- Project Status -->
    <div style="display:flex; flex-direction:column; margin-bottom:18px;">
      <label style="font-weight:600; margin-bottom:8px; color:#333;">Project Status</label>
      <select name="ProjectStatus" id="ProjectStatus" required
              style="padding:10px; border:1px solid #bbb; border-radius:8px; font-size:14px; width:100%;">
        <option value="">-- Select Status --</option>
        <option value="Active">Active</option>
        <option value="Completed">Completed</option>
      </select>
    </div>

    <!-- Submit Button -->
    <button type="submit"
      style="background:#1976d2; color:white; padding:12px 25px; border:none; border-radius:8px; font-size:16px; 
             font-weight:600; cursor:pointer; display:block; margin:25px auto 0; transition:background 0.3s;">
      Register Project
    </button>

  </form>
</div>

</body>
</html>
""")

import footer
