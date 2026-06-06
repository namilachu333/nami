from django.urls import path
from app import views
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import messages
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    #back button
   # Django admin (default)
    path('admin/', admin.site.urls),
     # Main Pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('course/', views.courses, name='courses'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('team/', views.team, name='team'),
    path('testimonial/', views.testimonial, name='testimonial'),
    path('team/contact/', views.team_contact, name='team_contact'),

    # Authentication
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('student/home/', views.student_home, name='student_home'),
    path('tutor/home/', views.tutor_home, name='tutor_home'),

    # Student Section
    path('student/', views.student_home, name='student_home'),
    path('student/register/', views.student_register, name='student_register'),
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),

    # Tutor Section
    path('tutor/', views.tutor_home, name='tutor_home'),
    path('tutor/register/', views.tutor_register, name='tutor_register'),
    path('tutor/dashboard/', views.tutor_dashboard, name='tutor_dashboard'),

    # Admin Section
    path('admin-panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),

# Admin Panel Pages
    path('tracking/', views.course_tracking, name='course_tracking'),
    path('courses/', views.manage_courses, name='manage_courses'),
    path('control/', views.admin_control, name='admin_control'),
    path('tutors/', views.manage_tutors, name='manage_tutors'),
    path('exams/', views.manage_exams, name='manage_exams'),
    path('certificates/', views.manage_certificates, name='manage_certificates'),
    path('feedback/', views.manage_feedback, name='manage_feedback'),
    path('settings/', views.manage_settings, name='manage_settings'),

    #student home
    path('student/edit/', views.edit_profile, name='student_edit'),
    path('student/edit/', views.student_edit_redirect),
    path('edit/', views.edit_profile, name='edit_profile'),
    path('contact-tutor/', views.contact_tutor, name='contact_tutor'),
    path('progress/', views.progress_tracker, name='progress_tracker'),
    path('manage/', views.manage_courses, name='manage_courses'),
    path('contact/', views.contact_page, name='contact'),
    path('student/contact/', views.student_contact_redirect),


    #study materials
    path('study/', views.study_materials, name='study_materials'),




    #Tutor Dashboard
    path('tutor/manage/', views.manage_courses, name='manage_courses'),
    path('tutor/students/', views.manage_students, name='manage_students'),
    path('tutor/materials/', views.upload_materials, name='upload_materials'),
    path('tutor/exams/', views.create_exams, name='create_exams'),
    path('tutor/certificates/', views.certificates_page, name='certificates_page'),
    path('tutor/contact/', views.contact_admin, name='contact_admin'),
    #tutor home

  #course run
    path('course/<slug:course_name>/', views.course_detail, name='course_detail'),
 #couse category
path('courses/', views.course_category, name='course_category'),

    # course
    path('digital/', views.digital_marketing, name='digital_marketing'),
    path('data/', views.data_science, name='data_science'),
    path('cyber/', views.cyber_security, name='cyber_security'),
    path('artificial/', views.artificial_intelligence, name='artificial_intelligence'),
    path('python/', views.python_django, name='python_django'),

   #course dashboard
    path('data d/', views.data_dashboard, name='data_dashboard'),
    path('cyber d/', views.cyber_dashboard, name='cyber_dashboard'),
    path('digital d/', views.digital_dashboard, name='digital_dashboard'),
    path('artificial d/', views.artificial_dashboard, name='artificial_dashboard'),
    path('python d/', views.python_dashboard, name='python_dashboard'),

    # students enrolled
    path('john/', views.student_john, name='student_john'),
    path('jane/', views.student_jane, name='student_jane'),
    path('michael/', views.student_michael, name='student_michael'),
    path('emily/', views.student_emily, name='student_emily'),
    path('david/', views.student_david, name='student_david'),
    # testimonial
    path('testimonial/', views.testimonial_view, name='testimonial'),
    path('index', views.index_view, name='home'),
    path('course/', views.courses_view, name='courses'),
    path('team/', views.team_view, name='team'),
    path('contact/', views.contact_view, name='contact'),
    path('testimonials/', views.testimonial_index, name='testimonial_index'),

    # Student Message Page URLs
    # -----------------------------
    path('john m/', views.john_message, name='john_message'),
    path('jane m/', views.jane_message, name='jane_message'),
    path('michael m/', views.michael_message, name='michael_message'),
    path('emily m/', views.emily_message, name='emily_message'),
    path('david m/', views.david_message, name='david_message'),

    # Change Password Page

    path('change-password/', views.change_password, name='change_password'),
    # Update Subjects Page
    path('update-subject/', views.update_subjects, name='update_subjects'),
# Testimonial page view
#payment
path('payment/', views.payment, name='payment'),
path('payment/', views.payment_invoice, name='payment_invoice'),
path('payment success/', views.payment_success, name='payment_success'),
path('payment failed/', views.payment_failed, name='payment_failed'),
#reports certificate page
path("download-report/", views.download_full_report, name="download_report"),
    #back button
path('back/', views.back_button_page, name='back_button'),
    #manage users in admin control

]

# Static & Media Files (in DEBUG mode)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
