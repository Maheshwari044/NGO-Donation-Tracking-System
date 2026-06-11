#!C:/Python310/python.exe             
import cgi                   
import cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()     
print("Content-Type:text/html\n")
print("""
<!DOCTYPE html>
<html dir="ltr">
<head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Admin Login</title>
    <link rel="icon" type="image/png" sizes="16x16" href="../../assets/images/favicon.png">
    <link href="../../dist/css/style.min.css" rel="stylesheet">
</head>
<body>
    <div class="main-wrapper">
        <div class="auth-wrapper d-flex no-block justify-content-center align-items-center" style="background:url(../../assets/images/big/auth-bg.jpg) no-repeat center center;">
            <div class="auth-box">
                <div id="loginform">
                    <div class="logo">
                        <span class="db">
                          <b class="logo-icon">
                            <img src="../../assets/images/logo1.png" alt="logo" style="width:190px; height:80px; object-fit:cover;" >
                        </b>
                            
                        
                    </div>
                    <div class="row">
                        <div class="col-12">
                            <form class="form-horizontal m-t-20" action="AdminLoginBackend.py" method="POST">

    <!-- Username Field -->
    <div class="input-group mb-3">
        <div class="input-group-prepend">
            <span class="input-group-text" id="basic-addon1">
                <i class="ti-user"></i>
            </span>
        </div>
        <input type="text" class="form-control form-control-lg" 
            placeholder="Enter your Phone Number" 
            name="PhoneNo" id="PhoneNo" 
            required
            pattern="^\d{10}$">
    </div>

    

    <!-- Password Field -->
    <div class="input-group mb-3">
        <div class="input-group-prepend">
            <span class="input-group-text" id="basic-addon2">
                <i class="ti-pencil"></i>
            </span>
        </div>
        <input type="password" class="form-control form-control-lg" 
            placeholder="Password" 
            name="Password" id="Password" 
            required
            pattern="^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d@$!%*#?&]{6,20}$"
            title="Password must be 6–20 characters long, contain at least one letter and one number.">
    </div>

    <!-- Submit Button -->
    <div class="form-group text-center">
        <div class="col-xs-12 p-b-20">
            <button class="btn btn-block btn-lg btn-info" type="submit">Log In</button>
        </div>
    </div>

</form>

                        </div>
                    </div>
                </div>
               
                    </div>
                </div>
            </div>
        </div>
    </div>
    <script src="../../assets/libs/jquery/dist/jquery.min.js"></script>
    <script src="../../assets/libs/popper.js/dist/umd/popper.min.js"></script>
    <script src="../../assets/libs/bootstrap/dist/js/bootstrap.min.js"></script>
    <script>
        $(".preloader").fadeOut();
        $('#to-recover').on("click", function() {
            $("#loginform").slideUp();
            $("#recoverform").fadeIn();
        });
    </script>
</body>
</html>
""")