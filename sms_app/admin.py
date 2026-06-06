# sms_app/admin.py
from django.contrib import admin
from .models import UserProfile, ClassSection, StaffDetails, StudentDetails

admin.site.register(UserProfile)
admin.site.register(ClassSection)
admin.site.register(StaffDetails)
admin.site.register(StudentDetails)
