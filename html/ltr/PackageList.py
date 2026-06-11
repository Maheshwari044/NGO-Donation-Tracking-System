#!C:/Python310/python.exe
# -*- coding: utf-8 -*-

import cgi
import cgitb
import mysql.connector, sys
sys.stdout.reconfigure(encoding='utf-8')
import html
import header


cgitb.enable()

print("Content-Type: text/html; charset=utf-8")
print()  # Separate headers from body

# ---------- DB Connection ----------
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ngo",
        ssl_disabled=True
    )
    mycursor = mydb.cursor(dictionary=True)

    # ---------- Fetch Package List with Project Names ----------
   

    query = """
SELECT p.id AS PackageID, pr.ProjectTitle, p.PackageName, p.ItemName, p.Quantity, 
       p.Price, p.Status, p.Description
FROM packagemaster p
JOIN projectmaster pr ON pr.id = p.ProjectID
ORDER BY p.id ASC
"""

    mycursor.execute(query)
    packages = mycursor.fetchall()

    # ---------- HTML Table ----------
    print("""
    <div class="container mt-5">
        <div class="card shadow">
            <div class="card-header bg-primary text-white">
                <h4 class="mb-0">Package List</h4>
            </div>
            <div class="card-body table-responsive">
                <table class="table" id="myTable">
                    <thead class="table-dark">
                        <tr>
                            <th>ID</th>
                            <th>Project</th>
                            <th>Package Name</th>
                            <th>Item Name</th>
                            <th>Quantity</th>
                            <th>Price (₹)</th>
                            <th>Status</th>
                            <th>Description</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
    """)

    for idx, pkg in enumerate(packages, 1):
        # Safely convert to float for formatting
        try:
            price = float(pkg['Price'])
        except (ValueError, TypeError):
            price = 0.0
        

        print(f"""
            <tr>
                <td>{idx}</td>
                <td>{html.escape(pkg['ProjectTitle'])}</td>
                <td>{html.escape(pkg['PackageName'])}</td>
                <td>{html.escape(pkg['ItemName'])}</td>
                <td>{pkg['Quantity']}</td>
                <td>{price:.2f}</td>
                <td>{html.escape(pkg['Status'])}</td>
                <td>{html.escape(pkg['Description'])}</td>
                <td>
                    <a href='PackageEdit.py?PackageID={pkg["PackageID"]}' class='btn btn-sm btn-warning'>Edit</a>
                    <a href='PackageDelete.py?PackageID={pkg["PackageID"]}' class='btn btn-sm btn-danger' 
                       onclick="return confirm('Are you sure you want to delete this package?');">Delete</a>
                </td>
            </tr>
        """)

    print("""
                    </tbody>
                </table>
            </div>
        </div>
    </div>
    """)

except mysql.connector.Error as err:
    print(f"""
    <script>
    alert("❌ Database Error: {err}");
    </script>
    """)

finally:
    if 'mycursor' in locals():
        mycursor.close()
    if 'mydb' in locals():
        mydb.close()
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
            columns: [1, 2, 3, 4, 5, 6]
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
            columns: [1, 2, 3, 4, 5, 6]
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


