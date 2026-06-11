#!C:/Python310/python.exe
import cgi
import cgitb, sys, mysql.connector
cgitb.enable()
sys.stdout.reconfigure(encoding='utf-8')

print("Content-Type:text/html; charset=utf-8\n")

import header

form = cgi.FieldStorage()
empid = form.getvalue("empid")

# 🔹 Validate empid
if not empid:
    print("""
    <script>
        alert("Error: Campaign ID missing!");
        window.location.href='SpecialCampaignList.py';
    </script>
    """)
    import footer
    exit()

# 🔹 Database Connection
mydb = mysql.connector.connect(
    host="localhost", port="3306",
    user="root", password="", database="ngo",
    ssl_disabled=True, use_pure=True
)
mycursor = mydb.cursor()

# 🔹 Fetch record
query = "SELECT * FROM campaign WHERE id = %s"
mycursor.execute(query, (empid,))
myresult = mycursor.fetchone()

if not myresult:
    print(f"""
    <script>
        alert("No campaign found with ID {empid}");
        window.location.href='SpecialCampaignList.py';
    </script>
    """)
    import footer
    exit()

# 🔹 Extract data
id, image, title, description, date, requirement, quantity, price, status = myresult

# 🔹 HTML Output
print(f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Edit Special Campaign</title>
<link rel="stylesheet" href="vendor/bootstrap/css/bootstrap.min.css">
<style>
body {{
    padding-top: 130px;
    background-color: #f9f9f9;
}}
.container {{
    background: #fff;
    border-radius: 10px;
    padding: 30px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}}
img.preview {{
    width: 180px;
    border-radius: 10px;
    border: 1px solid #ccc;
    margin-top: 10px;
}}
label {{
    font-weight: 600;
}}
</style>
</head>
<body>

<div class="container">
    <h3 class="mb-4 text-success">Edit Special Campaign</h3>

    <form action="SpecialCampaignUpdate.py" method="POST" enctype="multipart/form-data">

        <div class="form-group mb-3">
            <label>Sr.No</label>
            <input type="number" class="form-control" name="id" value="{id}" readonly>
        </div>

        <div class="form-group mb-3">
            <label>Title</label>
            <input type="text" class="form-control" name="Title" value="{title}" required>
        </div>

        <div class="form-group mb-3">
            <label>Description</label>
            <textarea class="form-control" name="Description" rows="3" required>{description}</textarea>
        </div>

        <div class="form-group mb-3">
            <label>Date</label>
            <input type="date" class="form-control" name="Date" value="{date}" required>
        </div>

        <div class="form-group mb-3">
            <label>Requirement</label>
            <input type="text" class="form-control" name="Requirement" value="{requirement}" required>
        </div>

        <div class="form-group mb-3">
            <label>Quantity</label>
            <input type="number" class="form-control" name="Quantity" value="{quantity}" required>
        </div>

        <div class="form-group mb-3">
            <label>Price (₹)</label>
            <input type="number" step="0.01" class="form-control" name="Price" value="{price}" required>
        </div>

        <div class="form-group mb-3">
            <label>Status</label>
            <select class="form-select" name="Status" required>
                <option value="">Select Status</option>
                <option value="Pending" {"selected" if status=="Pending" else ""}>Pending</option>
                <option value="Active" {"selected" if status=="Active" else ""}>Active</option>
                <option value="Completed" {"selected" if status=="Completed" else ""}>Completed</option>
            </select>
        </div>

        <div class="form-group mb-3">
            <label>Replace Image</label>
            <input type="file" class="form-control" name="Image" id="imageInput" accept="image/*">
            <img id="previewImg" src="/NGO/html/ltr/upload/campaign/{id}/{image}" class="preview" alt="Current Image">
            <input type="hidden" name="ReplaceImage" value="{image}">
        </div>

        <button type="submit" class="btn btn-success px-4">Update Campaign</button>
        <a href="SpecialCampaignList.py" class="btn btn-secondary ms-2">Cancel</a>
    </form>
</div>

<script src="vendor/bootstrap/js/bootstrap.bundle.min.js"></script>
<script>
// 🔹 Live image preview
document.getElementById('imageInput').addEventListener('change', function(event) {{
    const preview = document.getElementById('previewImg');
    const file = event.target.files[0];
    if (file) {{
        preview.src = URL.createObjectURL(file);
    }}
}});
</script>

</body>
</html>
""")

import footer
