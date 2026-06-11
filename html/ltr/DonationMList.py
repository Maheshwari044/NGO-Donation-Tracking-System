#!C:/Python310/python.exe
import cgi
import cgitb, sys
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
#print("Content-Type:text/html\n")   # ही ओळ आवश्यक आहे

import header
import mysql.connector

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
query = "select * from donationmaster"
mycursor.execute(query)
myresult = mycursor.fetchall()

rows = ""
for x in myresult:
    rows += f"""
    <tr>
        <td>{x[0]}</td>
        <td>{x[1] if x[1] else '—'}</td>
        <td>{x[2] if x[2] else '—'}</td>
        <td>{x[3] if x[3] else '—'}</td>
        <td>{x[4]}</td>
        <td>{x[5]}</td>
        <td>{x[6]}</td>
        <td>{x[7]}</td>
        <td>
            <a href='DonationMEdit.py?id={x[0]}' style='text-decoration:none; color:#1976d2; font-weight:600;'>Edit</a> |
            <a href='DonationMDelete.py?id={x[0]}' style='text-decoration:none; color:red; font-weight:600;'>Delete</a>
        </td>
    </tr>
    """
    

print(f"""
<html>
<head>
    <title>Donation Table</title>
</head>
<body>
<div class="page-wrapper" style="margin-left:230px; margin-top:70px;">
    <div class="container-fluid">
        <div class="card">
            <div class="card-body">
                <h3>Donation Table</h3><br>
                <div class="table-responsive">
                    <table class="table" id="myTable" >
                        <thead>
                            <tr>
                                    <th>ID</th>
                                    <th>Donor Name</th>
                                    <th>Project Name</th>
                                    <th>Package Name</th>
                                    <th>Amount</th>
                                    <th>Payment Status</th>
                                    <th>Payment Mode</th>
                                    <th>Payment Date</th>
                                    <th>Action</th>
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
