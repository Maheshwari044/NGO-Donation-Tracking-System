#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
import cgitb
cgitb.enable()

print("Content-Type:text/html; charset=utf-8\n")
print(u"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NGO</title>
    <link rel="icon" type="image/png" href="images/icons/favicon.png"/>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/material-design-iconic-font@2.2.0/dist/css/material-design-iconic-font.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
  

       
</head>

<body class="animsition">

<nav class="navbar navbar-expand-lg navbar-light bg-light shadow-sm">
  <div class="container">
    <a class="navbar-brand me-4" href="index.py">
      <img src="/NGO/images/icons/logoo.jpeg" alt="Logo" style="height:50px;">
    </a>

    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarContent">
      <span class="navbar-toggler-icon"></span>
    </button>

    <div class="collapse navbar-collapse" id="navbarContent">
      <ul class="navbar-nav me-auto mb-2 mb-lg-0">
        <li class="nav-item"><a class="nav-link px-3" href="index.py">Home</a></li>
        <li class="nav-item"><a class="nav-link px-3" href="about.py">About</a></li>
        <li class="nav-item"><a class="nav-link px-3" href="#" id="myprojectLink">Project</a></li>
         <li class="nav-item"><a class="nav-link px-3" href="SpecialDonationFrontend.py" >Special Donation</a></li>
      
      <li class="nav-item"><a class="nav-link px-3" href="SpecialDonationCampaign.py">Special Campaign</a></li>

        <li class="nav-item"><a class="nav-link px-3" href="contact.py">Contact</a></li>
      </ul>

      <!-- User Section -->
      <div id="userSection" class="d-flex align-items-center"></div>
    </div>
  </div>
</nav>

<script>
// ✅ Manage login and user info via localStorage
document.addEventListener("DOMContentLoaded", function() {
    const uid = localStorage.getItem("uid");
    const uname = localStorage.getItem("FirstName");
    const userSection = document.getElementById("userSection");
    const myProjectLink = document.getElementById("myprojectLink");

    if (uid && uname) {
        // If logged in
        userSection.innerHTML = `
        <ul class="navbar-nav ms-auto align-items-center">
            <li class="nav-item dropdown">
                <a class="nav-link dropdown-toggle d-flex align-items-center" href="#" id="userDropdown" role="button"
                   data-bs-toggle="dropdown" aria-expanded="false" style="font-size:1.2rem;">
                    <i class="zmdi zmdi-account me-2" style="font-size:1.6rem;"></i> ${uname}
                </a>
                <ul class="dropdown-menu dropdown-menu-end" aria-labelledby="userDropdown">
                    <li><a class="dropdown-item" href="Profile.py?uid=${uid}"><i class="fa-solid fa-user" style="color:#007bff; margin-right:8px;"></i>My Profile</a></li>
                    <li><a class="dropdown-item" href="DonationHistory.py?uid=${uid}"><i class="fa-solid fa-hand-holding-heart" style="color:#e63946; margin-right:8px;"></i>Donation History</a></li>
                    <li><a class="dropdown-item" href="Registration.py?uid=${uid}"><i class="fa-solid fa-id-card" style="color:#ff8800; margin-right:8px;"></i>Registration</a></li>
                    <li><a class="dropdown-item" href="DonorDashboard.py?uid=${uid}"><i class="fa-solid fa-gauge-high" style="color:#28a745; margin-right:8px;"></i> Dashboard</a></li>
                    <li><hr class="dropdown-divider"></li>
                    <li><a class="dropdown-item" href="#" onclick="logoutUser()"><i class="fa-solid fa-right-from-bracket" style="color:#6c757d; margin-right:8px;"></i>Logout</a></li>
                </ul>
            </li>
        </ul>`;

        // ✅ Set dynamic link for Project
        myProjectLink.href = `project.py?uid=${uid}`;
    } else {
        // If not logged in
        userSection.innerHTML = `
        <a href="Registration.py" class="btn btn-outline-primary me-2 px-3">Register</a>
        <a href="Login.py" class="btn btn-primary px-3">Login</a>`;
        myProjectLink.href = "Login.py";
    }
});

// ✅ Logout
function logoutUser() {
    localStorage.clear();
    alert("Logged out successfully!");
    window.location.href = "Login.py";
}
</script>
      

<script>
// ✅ UID localStorage मधून घे आणि URL मध्ये pass कर
document.addEventListener("DOMContentLoaded", function() {
    const uid = localStorage.getItem("uid");
    if (uid) {
        const currentUrl = new URL(window.location.href);
        if (!currentUrl.searchParams.has("uid")) {
            // जर URL मध्ये uid नसेल, तर तो add कर
            currentUrl.searchParams.set("uid", uid);
            window.location.href = currentUrl.toString();
        }
    }
});
</script>



<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
<script>
    $(document).ready(function(){
    $('.has-arrow').on('click', function(){
        $(this).next('.collapse').toggleClass('show');
    });
    });
    </script>      
</body>
</html>
""")
