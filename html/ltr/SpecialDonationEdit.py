#!C:/Python310/python.exe
import cgi, cgitb, sys, mysql.connector, os
sys.stdout.reconfigure(encoding='utf-8')
cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")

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

# --- Get empid ---
form = cgi.FieldStorage()
empid = form.getvalue("empid")

if not empid:
    print("""
    <script>
        alert("Error: empid missing in URL!");
        window.location.href='SpecialDonationList.py';
    </script>
    """)
    import footer
    sys.exit()

# --- Fetch record ---
query = "SELECT * FROM specialdonation WHERE id = %s"
mycursor.execute(query, (empid,))
record = mycursor.fetchone()

if not record:
    print(f"""
    <script>
        alert("No record found for ID {empid}");
        window.location.href='SpecialDonationList.py';
    </script>
    """)
    import footer
    sys.exit()

id, image, title, description, requirement, quantity, price, status = record

# --- HTML ---
print(f"""
<div class="page-wrapper">
    <div class="page-breadcrumb">
        <h4 class="page-title text-center mt-3" style="color:#2c3e50;">Edit Special Donation</h4>
    </div>

    <div class="container-fluid">
        <div class="card shadow-lg" style="max-width:800px; margin:auto; border-radius:20px;">
            <div class="card-body">
                <h3 class="card-title text-center" style="color:#16a085; margin-bottom:25px;">Update Donation Details</h3>

                <form class="m-t-30" action="SpecialDonationUpdate.py" method="POST" enctype="multipart/form-data">
                    
                    <input type="hidden" name="id" value="{id}">
                    <input type="hidden" name="ReplaceImage" value="{image}">

                    <div style="text-align:center;">
                        <img id="preview" src="/NGO/html/ltr/upload/SpecialDonation/{id}/{image}" 
                             onerror="this.src='/NGO/html/ltr/assets/images/noimage.png';"
                             style="width:150px; height:120px; border-radius:10px; object-fit:cover; box-shadow:0 0 6px rgba(0,0,0,0.2); margin-bottom:15px;">
                        <br>
                        <input type="file" name="Images" accept="image/*" onchange="previewImage(event)"
                               style="margin-top:10px;"/>
                    </div>

                    <div class="form-group mt-3">
                        <label>Donation Title</label>
                        <input type="text" class="form-control" name="DonationTitle" value="{title}" required>
                    </div>

                    <div class="form-group mt-3">
                        <label>Description</label>
                        <textarea class="form-control" name="Description" rows="3" required>{description}</textarea>
                    </div>

                    <div class="form-group mt-3">
                        <label>Requirement</label>
                        <input type="text" class="form-control" name="Requirement" value="{requirement}" required>
                    </div>

                    <div class="form-group mt-3">
                        <label>Quantity</label>
                        <input type="number" class="form-control" name="Quantity" value="{quantity}" required>
                    </div>

                    <div class="form-group mt-3">
                        <label>Price (₹)</label>
                        <input type="text" class="form-control" name="Price" value="{price}" required>
                    </div>

                    <div class="form-group mt-3">
                        <label>Status</label>
                        <select class="form-control" name="Status" required>
                            <option value="">Select Status</option>
                            <option value="Pending" {"selected" if status=="Pending" else ""}>Pending</option>
                            <option value="Ongoing" {"selected" if status=="Ongoing" else ""}>Ongoing</option>
                            <option value="Completed" {"selected" if status=="Completed" else ""}>Completed</option>
                        </select>
                    </div>

                    <div style="text-align:center; margin-top:30px;">
                        <button type="submit" 
                                style="background:#16a085; color:white; border:none; padding:10px 25px; 
                                       border-radius:25px; font-size:16px; cursor:pointer;">
                            Update Donation
                        </button>
                        <a href="SpecialDonationList.py" 
                           style="margin-left:10px; text-decoration:none; background:#e74c3c; color:white; 
                                  padding:10px 20px; border-radius:25px;">Cancel</a>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>

<style>
    .form-control {{
        width: 100%;
        padding: 10px;
        border: 1px solid #ccc;
        border-radius: 10px;
        margin-top: 5px;
        transition: all 0.3s ease;
    }}
    .form-control:focus {{
        border-color: #16a085;
        box-shadow: 0 0 6px rgba(22,160,133,0.3);
        outline: none;
    }}
    label {{
        font-weight: 500;
        color: #2c3e50;
    }}
</style>

<script>
function previewImage(event) {{
    const reader = new FileReader();
    reader.onload = function() {{
        document.getElementById('preview').src = reader.result;
    }}
    reader.readAsDataURL(event.target.files[0]);
}}
</script>
""")

import footer
