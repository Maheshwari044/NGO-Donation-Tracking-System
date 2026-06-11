#!C:/Python310/python.exe
import cgi
import cgitb
cgitb.enable()
import header
import sys
sys.stdout.reconfigure(encoding='utf-8')
# print("Content-Type:text/html; charset=utf-8\n")

print("""     
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Registration Form</title>
  <!-- Bootstrap CSS v5.0.0 -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>

<body class="bg-light">

  <div class="container-fluid min-vh-100 d-flex justify-content-center align-items-center mt-5">
    <div class="col-md-6 col-lg-5">
      <div class="card shadow-lg border-0">
        <div class="card-body p-4">
          <h3 class="text-center mb-4 text-primary fw-bold">Registration</h3>

          <form action="RegistrationBackend.py" method="POST">
            
            <div class="mb-3">
              <label class="form-label fw-bold">Full Name</label>
              <input type="text" class="form-control" id="FullName" name="FullName" required>
            </div>

            <div class="mb-3">
              <label class="form-label fw-bold">Phone Number</label>
              <input type="text" class="form-control" id="PhoneNumber" name="PhoneNumber" required>
            </div>

            <div class="mb-3">
              <label class="form-label fw-bold">Email</label>
              <input type="email" class="form-control" id="Email" name="Email" required>
            </div>

            <div class="mb-3">
              <label class="form-label fw-bold">Password</label>
              <input type="password" class="form-control" id="Password" name="Password" minlength="6" required>
            </div>

            <div class="mb-3">
              <label class="form-label fw-bold">Date Of Birth</label>
              <input type="date" class="form-control" id="dob" name="dob" required>
            </div>

            <div class="mb-3">
              <label class="form-label fw-bold">Address</label>
              <input type="text" class="form-control" id="Address" name="Address" required>
            </div>

            <div class="d-grid">
              <button type="submit" class="btn btn-primary fw-bold">Register</button>
            </div>

            <div class="text-center mt-3">
              <small class="fw-bold">Already have an account? 
                <a href="Login.py" class="text-decoration-none">Login here</a>
              </small>
            </div>
          </form>

        </div>
      </div>
    </div>
  </div>

  <!-- Bootstrap JS Bundle (v5.0.0) -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0/dist/js/bootstrap.bundle.min.js"></script>

</body>
</html>
""")

import footer
