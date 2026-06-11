#!C:/Python310/python.exe
import cgitb; cgitb.enable()
import sys
sys.stdout.reconfigure(encoding='utf-8')
print("Content-Type:text/html; charset=utf-8\n")

import header

print("""
<div class="page-wrapper" style="margin-left:250px;">
  <div class="page-breadcrumb">
    <div class="row">
      <div class="col-5 align-self-center">
        <h4 class="page-title">Special Donation Form</h4>
      </div>
    </div>
  </div>

  <div class="container-fluid">
    <div class="row">
      <div class="col-12">
        <div class="card">
          <div class="card-body">
            <h4 class="card-title">Add New Campaign</h4>

            <form class="m-t-30" action="SpecialCampaignBackEnd.py" method="POST" enctype="multipart/form-data">

              <div class="form-group mb-3">
                <label>Image</label>
                <input type="file" class="form-control" name="Images" required>
              </div>

              <div class="form-group mb-3">
                <label>Title</label>
                <input type="text" class="form-control" name="Title" required>
              </div>

              <div class="form-group mb-3">
                <label>Description</label>
                <textarea class="form-control" name="Description" rows="3" required></textarea>
              </div>

              <div class="form-group mb-3">
                <label>Date</label>
                <input type="date" class="form-control" name="Date" required>
              </div>

              <div class="form-group mb-3">
                <label>Requirement</label>
                <textarea class="form-control" name="Requirement" rows="2" required></textarea>
              </div>

              <div class="form-group mb-3">
                <label>Quantity</label>
                <input type="number" class="form-control" name="Quantity" min="1" required>
              </div>

              <div class="form-group mb-3">
                <label>Price (₹)</label>
                <input type="number" class="form-control" name="Price" step="0.01" required>
              </div>

              <div class="form-group mb-3">
                <label>Status</label>
                <select class="form-select" name="Status" required>
                  <option value="">Select Status</option>
                  <option value="Active">Active</option>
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
</div>
""")

import footer
