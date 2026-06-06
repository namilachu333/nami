from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import logout
from .models import Student, Tutor  # Ensure 'app' is your app name
from django.contrib.auth.hashers import make_password
from reportlab.pdfgen import canvas
from django.http import HttpResponse

# Static Pages
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Save the message to the database or send email here

        messages.success(request, "Your message has been sent successfully!")
        return redirect('contact')  # Redirect back to the same page
    return render(request, 'contact.html')


def team_contact(request):

    return render(request, 'team/contact.html')

def courses(request):
    return render(request, 'courses.html')

def dashboard(request):
    return render(request, 'dashboard.html')

def team(request):
    return render(request, 'team.html')

def testimonial(request):
    return render(request, 'testimonial.html')


 #SESSION PROTECTED PAGES

def student_home(request):
    if request.session.get('user_role') != 'student':
        messages.error(request, "Please login as Student.")
        return redirect('login')

    return render(request, 'student_home.html')


def tutor_dashboard(request):
    if request.session.get('user_role') != 'tutor':
        messages.error(request, "Please login as Tutor.")
        return redirect('login')

    return render(request, 'tutor_dashboard.html')


def admin_dashboard(request):
    if request.session.get('user_role') != 'admin':
        messages.error(request, "Please login as Admin.")
        return redirect('login')

    return render(request, 'admin_dashboard.html')


# Login
def login_view(request):
    if request.method == "POST":
        u = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')
        print(u,password,role)

        if not all([u, password, role]):
            messages.warning(request, "Please fill all fields and select a role.")
            return render(request, 'login.html')

        # Student Login

        if role.lower() == "student":
                try:
                    student = Student.objects.get(username=u)
                    if check_password(password, student.password):
                        request.session['user_role'] = 'student'
                        request.session['user_name'] = student.full_name
                        messages.success(request, f"Welcome back, {student.full_name}!")
                        return redirect(student_home)
                    else:
                        messages.error(request, "Invalid password.")
                except Student.DoesNotExist:
                    messages.error(request, "Student not found.")


        # Tutor Login
        elif role.lower() == "tutor":
            print("tutor")
            try:
                tutor = Tutor.objects.get(username=u)
                if tutor.password==password:
                    request.session['user_role'] = 'tutor'
                    request.session['user_name'] = tutor.name
                    messages.success(request, f"Welcome, {tutor.name}!")
                    return render(request, 'tutor_dashboard.html')
                else:
                    messages.error(request, "Invalid password.")
                    print("Invalid password")
            except  Exception as e:
                print(e)
                messages.error(request, "Tutor not found.")

        # Admin Login
        elif role.lower() == "admin":
            if u == "admin" and password == ("admin"):
                request.session['user_role'] = 'admin'
                request.session['user_name'] = 'admin'
                messages.success(request, "Welcome Admin!")
                return redirect('admin_dashboard')
            else:
                messages.error(request, "Invalid admin credentials.")

        else:
            messages.warning(request, "Invalid role selected.")

    return render(request, 'login.html')

def student_home(request):
    return render(request, 'student_home.html')

def tutor_home(request):
    return render(request, 'tutor_home.html')

# Student Registration
def student_register(request):
    if request.method == "POST":
        # Get form data
        full_name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        dob = request.POST.get('dob')
        gender = request.POST.get('gender')
        education = request.POST.get('education')
        course = request.POST.get('course')
        mode = request.POST.get('mode')
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Validate fields
        if not all([full_name, email, phone, dob, gender, education, course, mode, username, password]):
            messages.error(request, "Please fill in all fields.")
            return render(request, 'student_register.html')

        # Check duplicate email
        if Student.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return render(request, 'student_register.html')

        # Save student
        Student.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            dob=dob,
            gender=gender,
            education_level=education,
            course=course,
            preferred_mode=mode,
            username=username,
            password=make_password(password)  # optional if you want hashing
        )

        messages.success(request, "Registration successful! You can now log in.")
        return render(request, 'login.html')

    return render(request, 'student_register.html')

# Tutor Registration

def tutor_register(request):
    if request.method == "POST":
        name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        qualification = request.POST.get('qualification')
        experience = request.POST.get('experience')
        subject = request.POST.getlist('subject_expertise')
        username=request.POST.get('username')
        password = request.POST.get('password')
        resume = request.FILES.get('resume')

        if not all([name, email, phone, qualification, experience,  username,password]):
            messages.error(request, "Please fill all required fields.")
            return render(request, 'tutor_register.html')

        if Tutor.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return render(request, 'tutor_register.html')

        if Tutor.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return render(request, 'tutor_register.html')

        resume_file = None
        if resume:
            fs = FileSystemStorage(location='media/resumes')
            resume_file = fs.save(resume.name, resume)

        Tutor.objects.create(
            name=name,
            email=email,
            phone=phone,
            qualification=qualification,
            experience=experience,
            subjects=",".join(subject),
            resume=resume_file,
            username=username,
            password=password,
        )

        messages.success(request, "Registration successful! You can now log in.")
        return render(request, 'login.html')

    return render(request, 'tutor_register.html')




# Logout
def logout_view(request):
    request.session.flush()
    return render(request,'index.html')


# Optional alias for admin logout
def admin_logout(request):
    return logout_view(request)


# Dashboards
def student_dashboard(request):
    return render(request, 'student_dashboard.html')

def tutor_dashboard(request):
    return render(request, 'tutor_dashboard.html')

def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')


# ADMIN MODULE MANAGEMENT PAGES
def course_tracking(request):
    return render(request, 'course_tracking.html')

def manage_courses(request):
    return render(request, 'courses.html')

def manage_students(request):
    return render(request, 'manage_students.html')


def admin_control(request):
    return render(request, 'admin_control.html')

def manage_tutors(request):
    return render(request, 'manage_tutors.html')

def manage_exams(request):
    return render(request, 'exams_results.html')

def manage_certificates(request):
    return render(request, 'certificates.html')

def manage_feedback(request):
    return render(request, 'feedback.html')

def manage_settings(request):
    return render(request, 'settings.html')

def admin(request):
    return render(request, 'logout.html')  # or redirect


#student home
def edit_profile(request):
    return render(request, 'edit_profile.html')
def student_edit_redirect(request):
    return redirect('edit_profile')  # if you have name='edit_profile' in urls.py

def contact_tutor(request):
    return render(request, 'contact_tutor.html')
def student_contact_redirect(request):
    return redirect('contact_tutor')  # using the name from your existing URL


def progress_tracker(request):
    return render(request, 'progress_tracker.html')

def my_courses(request):
    return render(request, 'my_course.html')

def contact_page(request):
    return render(request, 'contact.html')


#Tutor Dashboard

def manage_courses(request):
    return render(request, 'manage_courses.html')

def students(request):
    return render(request, 'manage_students.html')

def upload_materials(request):
    return render(request, 'upload_materials.html')

def create_exams(request):
    return render(request, 'create_exams.html')

def certificates_page(request):
    return render(request, 'certificates.html')
    # or certificates_dashboard.html — whichever name you use

def contact_admin(request):
    return render(request, 'contact_admin.html')

#tutor home
#course add
def course_detail(request, course_name):
    return render(request, 'course_detail.html', {'course_name': course_name})
 #course category
def course_category(request):
    return render(request, 'course_category.html')

#course
def digital_marketing(request):
    return render(request, 'digital_marketing.html')
def data_science(request):
    return render(request, 'data_science.html')

def cyber_security(request):
    return render(request, 'cyber_security.html')

def artificial_intelligence(request):
    return render(request, 'artificial_intelligence.html')

def python_django(request):
    return render(request, 'python_django.html')

#course dashboard
from django.shortcuts import render

# Data Science Dashboard
def data_dashboard(request):
    return render(request, 'data_dashboard.html')

# CyberSecurity Dashboard
def cyber_dashboard(request):
    return render(request, 'cyber_dashboard.html')

# Digital Marketing Dashboard
def digital_dashboard(request):
    return render(request, 'digital_dashboard.html')

# Artificial Intelligence Dashboard
def artificial_dashboard(request):
    return render(request, 'artificial_dashboard.html')

# Python & Django Dashboard
def python_dashboard(request):
    return render(request, 'python_dashboard.html')


# Student Views
def student_john(request):
    return render(request, 'student_john.html')

def student_jane(request):
    return render(request, 'student_jane.html')

def student_michael(request):
    return render(request, 'student_michael.html')

def student_emily(request):
    return render(request, 'student_emily.html')

def student_david(request):
    return render(request, 'student_david.html')
#testimonial
def testimonial_view(request):
    return render(request, 'testimonial.html')
def index_view(request):
    return render(request, 'index.html')

def courses_view(request):
    return render(request, 'courses.html')

def team_view(request):
    return render(request, 'team.html')

def contact_view(request):
    return render(request, 'contact.html')

#
def testimonial_index(request):
    return render(request, 'testimonial_index.html')

 #Student Message Pages Views
# -----------------------------

def john_message(request):
    return render(request, 'john_message.html')

def jane_message(request):
    return render(request, 'jane_message.html')

def michael_message(request):
    return render(request, 'michael_message.html')

def emily_message(request):
    return render(request, 'emily_message.html')

def david_message(request):
    return render(request, 'david_message.html')
# Change Password View
def change_password(request):
    return render(request, 'change_password.html')
# Update Subjects View
def update_subjects(request):
    return render(request, 'update_subjects.html')
# Testimonial page view

# PAYMENT MAIN PAGE
def payment(request):
    return render(request, 'payment.html')

# PAYMENT INVOICE PAGE
def payment_invoice(request):
    return render(request, 'payment_invoice.html')

# PAYMENT SUCCESS PAGE
def payment_success(request):
    return render(request, 'payment_success.html')

# PAYMENT FAILED PAGE
def payment_failed(request):
    return render(request, 'payment_failed.html')

#reports certificate page
def download_full_report(request):
    # Set the response for PDF file download
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="full_report.pdf"'

    # Create PDF
    p = canvas.Canvas(response)

    # Title
    p.setFont("Helvetica-Bold", 20)
    p.drawString(180, 800, "Student Performance Report")

    # Section Header
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, 760, "Report Summary")

    # Report Body
    p.setFont("Helvetica", 12)
    p.drawString(50, 730, "1. Student: John")
    p.drawString(50, 710, "   Course: Cyber Security")
    p.drawString(50, 690, "   Progress: 85%")
    p.drawString(50, 670, "   Status: Active")

    p.drawString(50, 630, "2. Student: Michael")
    p.drawString(50, 610, "   Course: Data Science")
    p.drawString(50, 590, "   Progress: 60%")
    p.drawString(50, 570, "   Status: Needs Attention")

    # Footer
    p.setFont("Helvetica-Oblique", 10)
    p.drawString(50, 530, "Generated by Online Tutor Platform")

    # Save PDF
    p.showPage()
    p.save()

    return response
#study materials
# View for student study materials page
def study_materials(request):
    # Optional: you can pass dynamic module data in the context later
    context = {
        "modules": [
            {
                "title": "Module 1: Introduction to Programming",
                "notes_pdf": "notes/module1-notes.pdf",
                "exam_pdf": "exam/module1-exam.pdf",
                "study_materials": [
                    {"type": "video", "url": "materials/module1-video.mp4", "name": "Lecture Video"},
                    {"type": "link", "url": "materials/module1-link.html", "name": "External Link"},
                    {"type": "pdf", "url": "materials/module1-pdf.pdf", "name": "Additional PDF"},
                ]
            },
            # Add more modules here if needed
        ]
    }
    return render(request, 'study_materials.html', context)
#back button tutor
def back_button_page(request):
    return render(request, 'back_button.html')

#manage users in admin control
