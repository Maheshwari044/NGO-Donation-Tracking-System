#!C:/Python310/python.exe
import cgi, cgitb, sys, mysql.connector
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html\n")

import header

# --- Database Connection ---
mydb = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="ngo",
    ssl_disabled=True,
    use_pure=True
)
mycursor = mydb.cursor()
mycursor.execute("SELECT * FROM specialdonation")
myresult = mycursor.fetchall()

# --- Generate Table Rows ---
tr_html = ""
for x in myresult:
    id = x[0]
    image = x[1]
    title = x[2]
    description = x[3]
    requirement = x[4]
    quantity = x[5]
    price = x[6]
    status = x[7]

    tr_html += f"""
    <tr style='text-align:center;'>
        <td>
            <a href="SpecialDonationDelete.py?empid={id}" title="Delete" style="color:#e74c3c; margin-right:10px;">
                <i class="fa fa-trash"></i>
            </a>
            <a href="SpecialDonationEdit.py?empid={id}" title="Edit" style="color:#3498db;">
                <i class="fa fa-pencil"></i>
            </a>
        </td>
        <td>{id}</td>
        <td>
            <img src="/NGO/html/ltr/upload/SpecialDonation/{id}/{image}" 
                 onerror="this.src='/NGO/html/ltr/assets/images/noimage.png';"
                 style="width:100px; height:80px; border-radius:10px; object-fit:cover; box-shadow:0 0 6px rgba(0,0,0,0.2);">
        </td>
        <td>{title}</td>
        <td>{description}</td>
        <td>{requirement}</td>
        <td>{quantity}</td>
        <td>₹{price}</td>
        <td>
            <span style="padding:4px 10px; border-radius:10px; 
                         background-color:{'#27ae60' if status=='Completed' else '#f1c40f' if status=='Ongoing' else '#e74c3c'};
                         color:white; font-weight:500;">
                {status}
            </span>
        </td>
    </tr>
    """

# --- Final HTML Page ---
print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <h4 class="page-title text-center mt-3" style="color:#2c3e50;">Special Donation List</h4>
    </div>

    <div class="container-fluid">
        <div class="card shadow-lg" style="border-radius:20px;">
            <div class="card-body">
                <h3 class="card-title text-center" style="color:#16a085; margin-bottom:25px;">Special Donations</h3>

                <div class="table-responsive">
                    <table class="table table-bordered table-hover align-middle" id="myTable" 
                           style="border-radius:10px; overflow:hidden; background:#f9f9f9;">
                        <thead style="background:#2c3e50; color:white; text-align:center;">
                            <tr>
                                <th>Action</th>
                                <th>ID</th>
                                <th>Image</th>
                                <th>Donation Title</th>
                                <th>Description</th>
                                <th>Requirement</th>
                                <th>Quantity</th>
                                <th>Price (₹)</th>
                                <th>Status</th>
                            </tr>
                        </thead>
                        <tbody>{tr_html}</tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>

<style>
    table tr:hover {{
        background-color: #ecf0f1 !important;
        transition: 0.3s ease;
    }}
</style>
""")
print("""
<!-- ============================================================== -->
            <!-- footer -->
            <!-- ============================================================== -->
            <footer class="footer text-center">
       All Rights Reserved by Xtreme admin. Designed and Developed by <a href="https://wrappixel.com/">WrapPixel</a>.
</footer>
            <!-- ============================================================== -->
            <!-- End footer -->
            <!-- ============================================================== -->
        </div>
        <!-- ============================================================== -->
        <!-- End Page wrapper  -->
        <!-- ============================================================== -->
    </div>
    <!-- ============================================================== -->
    <!-- End Wrapper -->
    <!-- ============================================================== -->
    <!-- ============================================================== -->
    
    <div class="chat-windows"></div>
    <!-- ============================================================== -->
    <!-- All Jquery -->
    <!-- ============================================================== -->
    <script src="../../assets/libs/jquery/dist/jquery.min.js"></script>
    <!-- Bootstrap tether Core JavaScript -->
    <script src="../../assets/libs/popper.js/dist/umd/popper.min.js"></script>
    <script src="../../assets/libs/bootstrap/dist/js/bootstrap.min.js"></script>
    <!-- apps -->
    <script src="../../dist/js/app.min.js"></script>
    <script src="../../dist/js/app.init.js"></script>
    <script src="../../dist/js/app-style-switcher.js"></script>
    <!-- slimscrollbar scrollbar JavaScript -->
    <script src="../../assets/libs/perfect-scrollbar/dist/perfect-scrollbar.jquery.min.js"></script>
    <script src="../../assets/extra-libs/sparkline/sparkline.js"></script>
    <!--Wave Effects -->
    <script src="../../dist/js/waves.js"></script>
    <!--Menu sidebar -->
    <script src="../../dist/js/sidebarmenu.js"></script>
    <!--Custom JavaScript -->
    <script src="../../dist/js/custom.min.js"></script>
      
      <!-- DataTables Core JS -->
<script src="https://cdn.datatables.net/1.11.3/js/jquery.dataTables.min.js"></script>

<!-- Buttons Extension JS -->
<script src="https://cdn.datatables.net/buttons/1.7.1/js/dataTables.buttons.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/buttons.flash.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/buttons.html5.min.js"></script>
<script src="https://cdn.datatables.net/buttons/1.7.1/js/buttons.print.min.js"></script>

<!-- Export File Support -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.1.3/jszip.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdfmake/0.1.32/pdfmake.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdfmake/0.1.32/vfs_fonts.js"></script>




<!--  Datatables-->                   
<script>
  $(document).ready(function() {
    // $('#myTable thead th').each(function () {
    //   var title = $(this).text();
    //   $(this).html('<label>' + title + '</label><br><input style="width:100px;" type="text" placeholder="Search Here" />');
    // });

    var table = $('#myTable').DataTable({
      dom: 'Bfrtip',
      buttons: [
        {
          extend: 'excelHtml5',
          title: 'Financial Year List',
          filename: 'Financial Year Details',
          text: 'Click Here to Download Excel Report',
          orientation: 'landscape',
          pageSize: 'A4',
          exportOptions: {
            columns: [1, 2, 3, 4, 5, 6, 7, 8, 9]
          }
        },
        {
          extend: 'print',
          text: 'Click here to Download / Print Report',
          orientation: 'landscape',
          pageSize: 'A4',
          customize: function (win) {
            $(win.document.body).css('font-size', '16pt');
            $(win.document.body).find('table').addClass('compact').css('font-size', 'inherit');
          },
          exportOptions: {
            columns: [1, 2, 3, 4, 5, 6, 7, 8, 9]
          }
        }
      ],
      initComplete: function () {
        this.api().columns().every(function () {
          var that = this;
          $('input', this.header()).on('keyup change clear', function () {
            if (that.search() !== this.value) {
              that.search(this.value).draw();
            }
          });
        });
      }
    });

    $('.buttons-print, .buttons-excel').addClass('btn waves-effect waves-light btn-infonew');
  });
</script>
 </body>

 </html>
      
</body>


<!-- Mirrored from themedesigner.in/demo/wrappixel/admin-template/xtreme/html/ltr/form-basic.html by HTTrack Website Copier/3.x [XR&CO'2014], Wed, 06 Jun 2018 05:49:09 GMT -->
</html>
""")   


