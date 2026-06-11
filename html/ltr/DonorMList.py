#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgitb, mysql.connector, os, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
import header
print("Content-Type:text/html\n")

# DB Connection
mydb = mysql.connector.connect(host="localhost", user="root", password="", database="ngo", use_pure=True)
cur = mydb.cursor()
cur.execute("SELECT * FROM donormaster")
donors = cur.fetchall()

rows = ""
for d in donors:
    Did = d[0]
    DonorName, Email, PhoneNo, Password, Address, DateofBirth, img_file = d[1], d[2], d[3], d[4], d[5], d[6], d[7]

    # Full server path
    server_img_path = f"C:/xampp/htdocs/NGO/html/ltr/upload/donor/{Did}/{img_file}" if img_file else ""
    if img_file and os.path.exists(server_img_path):
        web_img_path = f"/NGO/html/ltr/upload/donor/{Did}/{img_file}"
    else:
        web_img_path = "/NGO/html/ltr/upload/default.png"

    rows += f"""
    <tr>
        <td>
            <a href='DonorMDelete.py?pid={Did}'><i class='fa fa-trash'></i></a>
            <a href='DonorMEdit.py?pid={Did}'><i class='fa fa-pencil'></i></a>
        </td>
        <td>{Did}</td>
        <td>{DonorName}</td>
        <td>{Email}</td>
        <td>{PhoneNo}</td>
        <td>{Password}</td>
        <td>{Address}</td>
        <td>{DateofBirth}</td>
        <td><img src='{web_img_path}' style='width:80px;height:80px;border-radius:10px;'></td>
    </tr>
    """

print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <h4 class="page-title" style="margin-left:250px;">Donor List</h4>
    </div>
    <div class="container-fluid">
        <div class="card">
            <div class="card-body" style="margin-left:250px;">
                <h3 class="card-title">Donor Table</h3><br>
                <div class="table-responsive">
                    <table class="table" id="myTable">
                        <thead>
                            <tr>
                                <th>Action</th>
                                <th>Sr No.</th>
                                <th>Donor Name</th>
                                <th>Email</th>
                                <th>Phone No</th>
                                <th>Password</th>
                                <th>Address</th>
                                <th>Date of Birth</th>
                                <th>Profile Picture</th>
                            </tr>
                        </thead>
                        <tbody>
                            {rows}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </div>
</div>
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

