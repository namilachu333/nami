from django.contrib import admin
from .models import *

admin.site.register(Student)
admin.site.register(Tutor)
admin.site.register(Course)
admin.site.register(ContactMessage)

