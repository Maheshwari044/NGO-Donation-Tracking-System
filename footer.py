#!C:/Python310/python.exe
import cgi
import cgitb
import mysql.connector
cgitb.enable()

# print("Content-Type: text/html; charset=utf-8\n")
print("""
<footer class="text-light pt-5 pb-4" style="background-color: rgba(149, 11, 84, 1);">
  <div class="container">
    <div class="row align-items-start">

      <!-- Logo & About -->
      <div class="col-md-4 mb-4 text-center text-md-start">
        <a href="index.py" class="d-inline-block mb-2">
          <img src="/NGO/images/icons/logoo.jpeg" alt="NGO Logo" height="60">
        </a>
        <p class="mt-2">Our NGO is dedicated to improving lives through meaningful projects and campaigns. Join us to make a difference.</p>
      </div>

      <!-- Quick Links -->
      <div class="col-md-2 mb-4">
        <h5 class="text-uppercase fw-bold">Quick Links</h5>
        <ul class="list-unstyled">
          <li><a href="index.py" class="text-light text-decoration-none">Home</a></li>
          <li><a href="about.py" class="text-light text-decoration-none">About</a></li>
          <li><a href="project.py" class="text-light text-decoration-none">Projects</a></li>
          <li><a href="SpecialDonationFrontend.py" class="text-light text-decoration-none">Special Donations</a></li>
          <li><a href="contact.py" class="text-light text-decoration-none">Contact</a></li>
        </ul>
      </div>

      <!-- Contact Info -->
      <div class="col-md-3 mb-4">
        <h5 class="text-uppercase fw-bold">Contact Us</h5>
        <p><i class="zmdi zmdi-pin me-2"></i>123 NGO Street, City, Country</p>
        <p><i class="zmdi zmdi-email me-2"></i>info@ngo.org</p>
        <p><i class="zmdi zmdi-phone me-2"></i>+91 9876543210</p>
      </div>

      <!-- Social Media -->
      <div class="col-md-3 mb-4">
        <h5 class="text-uppercase fw-bold">Follow Us</h5>
        <div class="d-flex gap-2">
          <a href="#" class="btn btn-outline-light btn-sm rounded-circle d-flex align-items-center justify-content-center hover-shadow">
            <i class="zmdi zmdi-facebook"></i>
          </a>
          <a href="#" class="btn btn-outline-light btn-sm rounded-circle d-flex align-items-center justify-content-center hover-shadow">
            <i class="zmdi zmdi-instagram"></i>
          </a>
          <a href="#" class="btn btn-outline-light btn-sm rounded-circle d-flex align-items-center justify-content-center hover-shadow">
            <i class="zmdi zmdi-twitter"></i>
          </a>
          <a href="#" class="btn btn-outline-light btn-sm rounded-circle d-flex align-items-center justify-content-center hover-shadow">
            <i class="zmdi zmdi-youtube-play"></i>
          </a>
        </div>
      </div>

    </div>

    <hr class="bg-light">

    <!-- Copyright -->
    <div class="row">
      <div class="col text-center">
        <p class="mb-0">&copy; 2025 Your NGO Name. All Rights Reserved.</p>
      </div>
    </div>
  </div>
</footer>

<!-- Bootstrap JS -->

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>      

<!-- Bootstrap hover effect: use utilities -->
<script>
document.querySelectorAll('footer .btn').forEach(btn => {
  btn.addEventListener('mouseenter', () => btn.classList.add('btn-light', 'text-dark'));
  btn.addEventListener('mouseleave', () => btn.classList.remove('btn-light', 'text-dark'));
});
</script>
""")
