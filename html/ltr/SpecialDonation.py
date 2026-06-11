#!C:/Python310/python.exe
import cgi
import cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header

print("""
<!-- ============================================================== -->
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <div class="row">
            <div class="col-5 align-self-center">
                <h4 class="page-title">Special Donation Form</h4>
                <div class="d-flex align-items-center">
                    <nav aria-label="breadcrumb">
                        <ol class="breadcrumb">
                            <li class="breadcrumb-item"><a href="#">Home</a></li>
                            <li class="breadcrumb-item active" aria-current="page">Special Donation</li>
                        </ol>
                    </nav>
                </div>
            </div>
        </div>
    </div>

    <div class="container-fluid">
        <div class="row">
            <div class="col-12">
                <div class="card">
                    <div class="card-body" style="margin-left:250px;">
                        <h4 class="card-title">Special Donation</h4>
                        <h6 class="card-subtitle">All with bootstrap element classes</h6>
                        <form class="m-t-30" action="SpecialDonationBackEnd.py" method="POST" enctype="multipart/form-data">
      
                           <div class="form-group mb-3">
                                <label for="DonationTitle">Images</label>
                                <input type="file" class="form-control" id="Images" name="Images" placeholder="Enter Image " required>
                            </div>

                            <div class="form-group mb-3">
                                <label for="DonationTitle">Donation Title</label>
                                <input type="text" class="form-control" id="DonationTitle" name="DonationTitle" placeholder="Enter Donation Title" required>
                            </div>

                            <div class="form-group mb-3">
                                <label for="Description">Description</label>
                                <textarea class="form-control" id="Description" name="Description" rows="3" placeholder="Enter Description" required></textarea>
                            </div>

                            <div class="form-group mb-3">
                                <label for="Requirement">Requirement</label>
                                <textarea class="form-control" id="Requirement" name="Requirement" rows="2" placeholder="Enter Requirement" required></textarea>
                            </div>

                            <div class="form-group mb-3">
                                <label for="Quantity">Quantity</label>
                                <input type="number" class="form-control" id="Quantity" name="Quantity" placeholder="Enter Quantity" required>
                            </div>

                            <div class="form-group mb-3">
                                <label for="Price">Price (₹)</label>
                                <input type="number" step="0.01" class="form-control" id="Price" name="Price" placeholder="Enter Price" required>
                            </div>

                            <div class="form-group mb-3">
                                <label for="Status">Status</label>
                                <select class="form-select" id="Status" name="Status" required>
                                    <option value="">Select Status</option>
                                    <option value="Pending">Pending</option>
                                    <option value="Ongoing">Ongoing</option>
                                    <option value="Completed">Completed</option>
                                </select>
                            </div>

                            <button type="submit" class="btn btn-primary">Submit</button>
                        </form>
                    </div>
                </div>
            </div>
        </div>
    </div>
""")

import footer
