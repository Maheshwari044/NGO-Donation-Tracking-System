#!C:/Python310/python.exe
import sys
sys.stdout.reconfigure(encoding='utf-8')
import cgi, cgitb, mysql.connector
cgitb.enable()

print("Content-Type:text/html\n")

# Database connect
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ngo"
)
cursor = mydb.cursor(dictionary=True)

# ✅ Get ongoing campaigns
cursor.execute("SELECT * FROM campaign WHERE Status='Ongoing'")
campaigns = cursor.fetchall()
cursor.close()
mydb.close()

print("""
<html>
<head>
<title>Sparsh - Welcome</title>
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</head>
<body style="background-color:#f8f9fa;">

<h2 class="text-center mt-5 text-primary">Welcome to Sparsh 💖</h2>

<!-- Modal Trigger -->
<script>
window.onload = function() {
    var myModal = new bootstrap.Modal(document.getElementById('campaignModal'));
    myModal.show();
}
</script>

<!-- Modal -->
<div class="modal fade" id="campaignModal" tabindex="-1" aria-labelledby="campaignModalLabel" aria-hidden="true">
  <div class="modal-dialog modal-lg modal-dialog-centered">
    <div class="modal-content border-0 shadow-lg rounded-4">
      <div class="modal-header bg-primary text-white">
        <h5 class="modal-title" id="campaignModalLabel">✨ Ongoing Special Campaigns ✨</h5>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body">
""")

if campaigns:
    for c in campaigns:
        print(f"""
        <div class="card mb-3 shadow-sm">
          <div class="row g-0">
            <div class="col-md-4">
              <img src="{c['Image']}" class="img-fluid rounded-start" alt="Campaign Image">
            </div>
            <div class="col-md-8">
              <div class="card-body">
                <h5 class="card-title text-primary">{c['Title']}</h5>
                <p class="card-text">{c['Description'][:120]}...</p>
                <p class="card-text"><strong>Requirement:</strong> ₹{c['Requirement']}</p>
                <a href="DonateNow.py?id={c['id']}" class="btn btn-success btn-sm">Donate Now</a>
              </div>
            </div>
          </div>
        </div>
        """)
else:
    print("""
    <p class="text-center text-muted">No ongoing campaigns right now.</p>
    """)

print("""
      </div>
      <div class="modal-footer">
        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
      </div>
    </div>
  </div>
</div>

</body>
</html>
""")
