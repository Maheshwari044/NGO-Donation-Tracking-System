#!C:/Python310/python.exe
# -*- coding: utf-8 -*-
import cgitb, cgi, mysql.connector,header
cgitb.enable()

#print("Content-Type: text/html; charset=utf-8\n")

form = cgi.FieldStorage()
uid = form.getvalue('uid') # userid
# print(uid)
pid=form.getvalue('pid')# project id
# print(pid)

# ------------------ Database Connection ------------------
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

# ------------------ Fetch Project Details ------------------
project_query = "SELECT * FROM projectmaster WHERE id = %s"
mycursor.execute(project_query, (pid,))
project = mycursor.fetchone()

if not project:
    print(f"<h2 style='color:red; text-align:center;'>No project found for ID {pid}</h2>")
else:
    # ------------------ Fetch Related Packages ------------------
    package_query = """
        SELECT PackageName, ItemName, Quantity, Price 
        FROM packagemaster 
        WHERE ProjectID = %s
    """
    mycursor.execute(package_query, (pid,))
    packages = mycursor.fetchall()

    # ------------------ HTML Output ------------------
    print(f"""
    <!-- Project Details Page -->
    <section style="padding:60px 0; background-color:#f9f9f9; font-family:Poppins, sans-serif;">
        <div style="width:90%; margin:auto; display:flex; flex-wrap:wrap; gap:40px; align-items:flex-start;">

            <!-- Left Side: Project Image -->
            <div style="flex:1 1 400px; text-align:center;">
                <img src="html/ltr/upload/project/{project[0]}/{project[3]}" alt="{project[1]}"
                    onmouseover="this.style.transform='scale(1.05)';"
                    onmouseout="this.style.transform='scale(1)';"
                    style="width:100%; max-width:500px; border-radius:20px; box-shadow:0 8px 20px rgba(0,0,0,0.15); transition:transform 0.3s ease;">
            </div>

            <!-- Right Side: Project Info -->
            <div style="flex:1 1 400px;">
                <h2 style="font-size:2em; color:#2e8b57; font-weight:700; margin-bottom:10px;">
                    {project[1]}
                </h2>

                <h3 style="font-size:1.3em; color:#333; margin-top:20px; margin-bottom:15px;">Available Packages</h3>

                <form action="Payment.py" method="post" style="margin-top:20px;">
                    <input type="hidden" name="uid" value="{uid}">
                    <input type="hidden" name="pid" value="{pid}">
                    
    """)

    # ✅ Dynamic package loop
    if packages:
        for pkg in packages:
            PackageName, ItemName, Quantity, Price = pkg
            print(f"""
                    <label style="display:block; background:#fff; border-radius:12px; padding:20px; 
                                  box-shadow:0 6px 18px rgba(0,0,0,0.1); margin-bottom:15px; cursor:pointer;">
                        <input type="radio" name="package" value="{PackageName}" required>
                        <strong>{PackageName}</strong><br>
                        Item: {ItemName} | Quantity: {Quantity} | Price: Rs. {Price:.2f}
                    </label>
            """)
    else:
        print("<p style='color:red;'>No packages available for this project.</p>")

    # ✅ Rest of donation form
    print(f"""
                    

                    <div style="margin-top:25px;">
                        <label for="amount" style="font-weight:600; color:#333;">Enter Donation Amount (Rs.):</label><br>
                        <input type="number" id="amount" name="amount" required min="100" 
                               placeholder="Enter amount"
                               style="width:100%; max-width:300px; padding:10px; margin-top:8px; border-radius:8px; border:1px solid #ccc; font-size:15px;">
                    </div>

                    <button type="submit"
                            style="margin-top:25px; background-color:#2e8b57; color:#fff; border:none; 
                                   padding:10px 25px; border-radius:25px; font-size:16px; cursor:pointer;
                                   transition:all 0.3s ease;">
                        Proceed to Payment
                    </button>
                </form>
            </div>
        </div>
          
         


        <div style="width:90%; margin:50px auto 0; background:#fff; border-radius:15px; padding:30px;
                    box-shadow:0 6px 20px rgba(0,0,0,0.1); transition:all 0.3s ease;">
            <h3 style="color:#2e8b57; font-size:1.5em; margin-bottom:20px;">Project Description</h3>
            <p style="color:#555; font-size:16px; line-height:1.6;">
                {project[2]}
            </p>
        </div>
    </section>
""")
print("""
<!-- Bootstrap JS Bundle -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
""")

# ✅ Optional footer
import footer
