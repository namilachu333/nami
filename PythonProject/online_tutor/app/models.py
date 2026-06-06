from django.db import models

# -------------------------------
# COURSE MODEL
# -------------------------------
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.CharField(max_length=50, default='4 Months')
    mode = models.CharField(max_length=50, default='Self-Paced')

    def __str__(self):
        return self.title

# -------------------------------
# STUDENT MODEL
# -------------------------------
class Student(models.Model):
    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    ]

    EDUCATION_CHOICES = [
        ("High School", "High School"),
        ("Undergraduate", "Undergraduate"),
        ("Postgraduate", "Postgraduate"),
        ("Other", "Other"),
    ]

    COURSE_CHOICES = [
        ("Digital Marketing", "Digital Marketing"),
        ("Data Science", "Data Science"),
        ("Cyber Security", "Cyber Security"),
        ("Python & Django", "Python & Django"),
        ("Artificial Intelligence", "Artificial Intelligence"),
    ]

    MODE_CHOICES = [
        ("Online", "Online"),
        ("Offline", "Offline"),
        ("Self-paced", "Self-paced"),
    ]

    full_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    dob = models.DateField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    education_level = models.CharField(max_length=20, choices=EDUCATION_CHOICES)
    course = models.CharField(max_length=50, choices=COURSE_CHOICES)
    preferred_mode = models.CharField(max_length=20, choices=MODE_CHOICES)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.full_name
# TUTOR MODEL

class Tutor(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone=models.IntegerField()
    qualification = models.CharField(max_length=200)
    experience = models.CharField(max_length=100)
    subjects = models.CharField(max_length=200)
    resume=models.FileField()
    username=models.CharField(max_length=50,)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name
# CONTACT MESSAGE MODEL

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"

#RAZORPAY



