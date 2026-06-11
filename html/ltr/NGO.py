#!C:/Python310/python.exe
import cgi      # html support
import cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
# print("Content-Type:text/html\n") #use as value of p tag and read html tags 
import header
# Start  Code
print("""
 <!-- ============================================================== -->
        <!-- Page wrapper  -->
        <!-- ============================================================== -->
        <div class="page-wrapper">
            <!-- ============================================================== -->
            <!-- Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <div class="page-breadcrumb">
                <div class="row">
                    <div class="col-5 align-self-center">
                        <h4 class="page-title">Form Basic</h4>
                        <div class="d-flex align-items-center">
                            <nav aria-label="breadcrumb">
                                <ol class="breadcrumb">
                                    <li class="breadcrumb-item"><a href="#">Home</a></li>
                                    <li class="breadcrumb-item active" aria-current="page">Library</li>
                                </ol>
                            </nav>
                        </div>
                    </div>
                    
                </div>
            </div>
            <!-- ============================================================== -->
            <!-- End Bread crumb and right sidebar toggle -->
            <!-- ============================================================== -->
            <!-- ============================================================== -->
            <!-- Container fluid  -->
            <!-- ============================================================== -->
            <div class="container-fluid">
                <!-- ============================================================== -->
                <!-- Start Page Content -->
                <!-- ============================================================== -->
                <!-- row -->
                <div class="row">
                    <div class="col-12">
                        <div class="card">
                            <div class="card-body" style="margin-left:250px;">
                                <h4 class="card-title">Non-Governmental Organization </h4>
                                <h6 class="card-subtitle"> All with bootstrap element classies </h6>
                                <form class="m-t-30" action="NgoBackEnd.py" method="POST" enctype="multipart/form-data">

                                    <div class="form-group">
                                        <label for="exampleInputEmail1">Ngo Name</label>
                                        <input type="text" class="form-control" id="NgoName" name="NgoName">
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputEmail1">Description</label>
                                        <input type="text" class="form-control" id="Description" name="Description">
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Email</label>
                                        <input type="text" class="form-control" id="Email" name="Email">
                                    </div>
                                     <div class="form-group">
                                        <label for="exampleInputPassword1">PhoneNumber</label>
                                        <input type="number" class="form-control" id="PhoneNumber" name="PhoneNumber">
                                    </div> 
                                     <div class="form-group">
                                        <label for="exampleInputPassword1">Address</label>
                                        <input type="text" class="form-control" id="Address" name="Address">
                                    </div> 
                                   <div class="form-group">
                                        <label for="exampleInputPassword1">Logo Image</label>
                                        <input type="file" class="form-control" id="LogoImage" name="LogoImage">
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Instagram Link </label>
                                        <input type="url" class="form-control" id="Instagram" name="Instagram" placeholder="https://instagram.com/yourpage">
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Facebook Link </label>
                                        <input type="url" class="form-control" id="Facebook" name="Facebook" placeholder="https://facebook.com/yourpage">
                                    </div>
                                    <div class="form-group">
                                        <label for="exampleInputPassword1">Google / Other Link </label>
                                        <input type="url" class="form-control" id="Google" name="Google" placeholder="https://maps.google.com/...">
                                    </div>

                                    <button type="submit" class="btn btn-primary">Submit</button>
                                </form>
                            </div>
                        </div>
                    </div>
                </div>
                <!-- row -->
                <!-- ============================================================== -->
                <!-- End PAge Content -->
                <!-- ============================================================== -->
       
""")
import footer  # Import footer to complete the HTML structure