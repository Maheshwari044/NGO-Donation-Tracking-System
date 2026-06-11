#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgi, cgitb
cgitb.enable()
import header

#print("Content-Type:text/html; charset=utf-8\n")

print("""
<!DOCTYPE html>
<html dir="ltr" lang="en">
<head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Xtreme Admin Dashboard</title>

    <!-- CSS Files -->
    <link rel="icon" type="image/png" sizes="16x16" href="../../assets/images/favicon.png">
    <link href="../../dist/css/style.min.css" rel="stylesheet">

    <!-- DataTables CSS -->
    <link rel="stylesheet" href="https://cdn.datatables.net/1.11.3/css/jquery.dataTables.min.css">
    <link rel="stylesheet" href="https://cdn.datatables.net/buttons/1.7.1/css/buttons.dataTables.min.css">

    <!-- FontAwesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.0/css/all.min.css" crossorigin="anonymous" />
      
      <!-- DataTables Core CSS -->
      <link rel="stylesheet" href="https://cdn.datatables.net/1.11.3/css/jquery.dataTables.min.css">

      <!-- Buttons Extension CSS -->
      <link rel="stylesheet" href="https://cdn.datatables.net/buttons/1.7.1/css/buttons.dataTables.min.css">

     


</head>
<body>
    <!-- Preloader -->
    <div class="preloader">
        <div class="lds-ripple">
            <div class="lds-pos"></div><div class="lds-pos"></div>
        </div>
    </div>

    <!-- Main Wrapper -->
    <div id="main-wrapper">
        <!-- Topbar -->
        <header class="topbar">
            <nav class="navbar top-navbar navbar-expand-md navbar-dark">
                <div class="navbar-header">
                    <a class="nav-toggler d-block d-md-none" href="javascript:void(0)">
                        <i class="ti-menu ti-close"></i>
                    </a>
                    <a class="navbar-brand" href="index.html">
                        <b class="logo-icon">
                            <img src="../../assets/images/logo1.png" alt="logo" style="width:190px; height:100px; object-fit:cover;margin-top:20px;" >
                        </b>
                    </a>
                    <a class="topbartoggler d-block d-md-none" href="javascript:void(0)" 
                       data-toggle="collapse" data-target="#navbarSupportedContent">
                        <i class="ti-more"></i>
                    </a>
                </div>

                <div class="navbar-collapse collapse" id="navbarSupportedContent">
                    <!-- Left Nav -->
                    <ul class="navbar-nav float-left mr-auto">
                        <li class="nav-item d-none d-md-block">
                            <a class="nav-link sidebartoggler" href="javascript:void(0)">
                                <i class="mdi mdi-menu font-24"></i>
                            </a>
                        </li>
                    </ul>

                    <!-- Right Nav -->
                    <ul class="navbar-nav float-right">
                        <li class="nav-item dropdown">
                            <a class="nav-link dropdown-toggle text-muted waves-effect" href="#" data-toggle="dropdown">
                                <img id="userPhoto1" alt="user" class="rounded-circle" width="51">
                            </a>
                            <div class="dropdown-menu dropdown-menu-right user-dd">
                                <div class="d-flex no-block align-items-center p-15 bg-primary text-white">
                                    <div><img id="userPhoto2" alt="user" class="img-circle" width="60"></div>
                                    <div class="m-l-10">
                                        <h4 class="m-b-0" id="uname1"></h4>
                                        <p class="m-b-0" id="uemail1"></p>
                                    </div>
                                </div>
                                <a class="dropdown-item" id="accountLink"><i class="ti-user"></i> My Account</a>
                                
                                <a class="dropdown-item" href="AdminLogout.py"><i class="fa fa-power-off"></i> Logout</a>
                            </div>
                        </li>
                    </ul>
                </div>
            </nav>
        </header>

        <!-- Sidebar -->
        <aside class="left-sidebar" >
            <div class="scroll-sidebar">
                <nav class="sidebar-nav">
                    <ul id="sidebarnav">
                        <li>
                            <div class="user-profile d-flex m-t-20">
                                <div class="user-pic">
                                    <img id="userPhoto" alt="User" 
                                         style="width:40px; height:40px; border-radius:50%; object-fit:cover;">
                                </div>
                                <div class="user-content m-l-10">
                                    <a href="javascript:void(0)" id="Userdd" role="button" data-toggle="dropdown">
                                        <h5 class="m-b-0 user-name" id="uname"><i class="fa fa-angle-down"></i></h5>
                                        <span class="op-5 user-email" id="uemail"></span>
                                    </a>
                                    <div class="dropdown-menu dropdown-menu-right">
                                        <a id="accountLink2" href="myaccount.py" class="dropdown-item">My Account</a>
                                        
                                        <a class="dropdown-item" href="AdminLogout.py"><i class="fa fa-power-off"></i> Logout</a>
                                    </div>
                                </div>
                            </div>
                        </li>
                        <li class="nav-small-cap">--- All Pages</li>
      
                        <li class="sidebar-item" >
                            <a class="sidebar-link has-arrow waves-effect waves-dark" href="javascript:void(0)" aria-expanded="false" >
                                <i class="mdi mdi-view-dashboard" ></i><span class="hide-menu">Dashboard </span>
                            </a>
                            <ul aria-expanded="false" class="collapse first-level">
                                <li class="sidebar-item" ><a href="AdminDashboard.py" id=""  class="sidebar-link""><i class="mdi mdi-adjust"></i><span class="hide-menu">Admin Dashboard </span></a></li>
                                
                            </ul>
                        </li>
      

                       
      
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="AdminLogin.py"><i class="mdi mdi-logout"></i><span class="hide-menu">Login</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="AdminLogin.py" class="sidebar-link">Login</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">About</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="AboutList.py" class="sidebar-link">About List</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Donor Master</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="DonorMaster.py" class="sidebar-link">Add Donor</a></li>
                                <li><a href="DonorMList.py" class="sidebar-link">Donor List</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">NGO Master</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="NGO.py" class="sidebar-link">Add NGO</a></li>
                                <li><a href="NgoList.py" class="sidebar-link">NGO List</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Project Master</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="ProjectMaster.py" class="sidebar-link">Add Project</a></li>
                                <li><a href="ProjectMList.py" class="sidebar-link">Project List</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Package Master</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="PackageMaster.py" class="sidebar-link">Add Package</a></li>
                                <li><a href="PackageList.py" class="sidebar-link">Package List</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Donation Master</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="DonationMaster.py" class="sidebar-link">Add Donation</a></li>
                                <li><a href="DonationMList.py" class="sidebar-link">Donation List</a></li>
                                <li><a href="AdminDonationHistory.py" class="sidebar-link"> View Donation History</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Special Donation</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="SpecialDonation.py" class="sidebar-link">Add Special Donation</a></li>
                                <li><a href="SpecialDonationList.py" class="sidebar-link">Special Donation List</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu"> Special Donation Donor</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="SpecialDonationDonar.py" class="sidebar-link">Add Special Donor</a></li>
                                <li><a href="SpecialDonationdonarList.py" class="sidebar-link">Special Donor List</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu"> Special Campaign</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="SpecialCampaign.py" class="sidebar-link">Add Special Campaign</a></li>
                                <li><a href="SpecialCampaignList.py" class="sidebar-link">Special Campaign List</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-view-dashboard"></i><span class="hide-menu">Contact </span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="ContactList.py" class="sidebar-link">Contact List</a></li>
                            </ul>
                        </li>
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="javascript:void(0)"><i class="mdi mdi-account"></i><span class="hide-menu">Registered User</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="RegistrationList.py" class="sidebar-link">RegistrationL List</a></li>
                            </ul>
                        </li>
                        
                        <li class="sidebar-item">
                            <a class="sidebar-link has-arrow" href="AdminLogout.py"><i class="mdi mdi-logout"></i><span class="hide-menu">Logout</span></a>
                            <ul class="collapse first-level" style="margin-left:40px;">
                                <li><a href="AdminLogout.py" class="sidebar-link">Logout</a></li>
                            </ul>
                        </li>
                    </ul>
                </nav>
            </div>
        </aside>
    </div>
""")
print("""
    <script>
    window.addEventListener('DOMContentLoaded', () => {
    let uname = localStorage.getItem("FullName") || "Guest";
    let uname1 = localStorage.getItem("FullName") || "Guest";
    let uemail = localStorage.getItem("Email") || "Guest";
    let uemail1 = localStorage.getItem("Email") || "Guest";  
    let photo = localStorage.getItem("Photo");
    let uid = localStorage.getItem("id");

    document.getElementById("uname").innerHTML = uname;
    document.getElementById("uname1").innerHTML = uname1;
    document.getElementById("uemail").innerHTML = uemail;
    document.getElementById("uemail1").innerHTML = uemail1;

    let accountLink = document.getElementById("accountLink");
    if (uid && accountLink) {
        accountLink.href = "myaccount.py?uid=" + uid;
    }

    let accountLink1 = document.getElementById("accountLink1");
    if (uid && accountLink1) {
        accountLink1.href = "myaccount.py?uid=" + uid;
    }
      
    
      

// ✅ Dynamic donor dashboard link
    let donorLink = document.querySelector('a[href="DonorDashboard.py?uid={uid}"]');
    if (donorLink && uid) {
        donorLink.href = `DonorDashboard.py?uid=${uid}`;
    }





   if (photo && uid) {
    document.getElementById("userPhoto").src = `/NGO/html/ltr/upload/admin/${uid}/${photo}`;
    document.getElementById("userPhoto1").src = `/NGO/html/ltr/upload/admin/${uid}/${photo}`;
    document.getElementById("userPhoto2").src = `/NGO/html/ltr/upload/admin/${uid}/${photo}`;
      console.log(photo);
} else {
    document.getElementById("userPhoto").src = "/NGO/html/ltr/upload/default.png";
    document.getElementById("userPhoto1").src = "/NGO/html/ltr/upload/default.png";
    document.getElementById("userPhoto2").src = "/NGO/html/ltr/upload/default.png";
}

});

</script>

""")

