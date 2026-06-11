#!C:/Python310/python.exe
import cgitb; cgitb.enable()
import sys
sys.stdout.reconfigure(encoding='utf-8')
import header
print("Content-Type:text/html; charset=utf-8\n")

print("""
<div class="page-wrapper">
  <div class="page-breadcrumb">
    <div class="row">
      <div class="col-5 align-self-center">
        <h4 class="page-title">Add Slider Image</h4>
      </div>
    </div>
  </div>

  <div class="container-fluid">
    <div class="row">
      <div class="col-12">
        <div class="card">
          <div class="card-body">
            <h4 class="card-title">Upload New Image</h4>

            <form class="m-t-30" action="SliderBackEnd.py" method="POST" enctype="multipart/form-data">

              <div class="form-group mb-3">
                <label>Slider Image</label>
                <input type="file" class="form-control" name="Image" required>
              </div>

              <div class="form-group mb-3">
                <label>Status</label>
                <select class="form-select" name="Status" required>
                  <option value="">Select Status</option>
                  <option value="Active">Active</option>
                  <option value="Inactive">Inactive</option>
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