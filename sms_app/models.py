# sms_app/models.py
import uuid
from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('staff', 'Staff'),
        ('student', 'Student'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    id_uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.user.username} - {self.role}"


class StaffDetails(models.Model):
    GENDER_CHOICES = [('M', 'Male'), ('F', 'Female'), ('O', 'Other')]
    
    profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='staffdetails')
    
    # Extra Fields for Staff
    staff_id_code = models.CharField(max_length=20, unique=True, blank=True, null=True) # e.g., EMP202601
    department = models.CharField(max_length=100, default="General Education")
    qualification = models.CharField(max_length=150, blank=True, null=True) # e.g., M.Sc., B.Ed.
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    email_address = models.EmailField(blank=True, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='M')
    date_of_joining = models.DateField(blank=True, null=True)
    blood_group = models.CharField(max_length=5, blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.profile.user.username


class ClassSection(models.Model):
    name = models.CharField(max_length=50, unique=True) # e.g., "Class 10-A"
    room_number = models.CharField(max_length=10, blank=True, null=True)
    floor = models.CharField(max_length=10, blank=True, null=True)
    
    # Subject Handlers linked directly to Staff members
    maths_teacher = models.ForeignKey(StaffDetails, on_delete=models.SET_NULL, null=True, blank=True, related_name='maths_classes')
    science_teacher = models.ForeignKey(StaffDetails, on_delete=models.SET_NULL, null=True, blank=True, related_name='science_classes')
    english_teacher = models.ForeignKey(StaffDetails, on_delete=models.SET_NULL, null=True, blank=True, related_name='english_classes')

    def __str__(self):
        return self.name


class StudentDetails(models.Model):
    GENDER_CHOICES = [('M', 'Male'), ('F', 'Female'), ('O', 'Other')]
    BLOOD_GROUP_CHOICES = [
        ('A+', 'A+'), ('A-', 'A-'), 
        ('B+', 'B+'), ('B-', 'B-'), 
        ('O+', 'O+'), ('O-', 'O-'), 
        ('AB+', 'AB+'), ('AB-', 'AB-')
    ]

    profile = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='studentdetails')
    assigned_section = models.ForeignKey(ClassSection, on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    
    # Extra Fields for Students
    roll_number = models.CharField(max_length=20, unique=True, blank=True, null=True)
    parent_name = models.CharField(max_length=100)
    parent_phone = models.CharField(max_length=15, blank=True, null=True)
    emergency_contact_name = models.CharField(max_length=100, blank=True, null=True)
    emergency_contact_phone = models.CharField(max_length=15, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='M')
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUP_CHOICES, blank=True, null=True)
    residential_address = models.TextField(blank=True, null=True)
  # Change auto_now_add=True to null=True, blank=True temporarily
    enrollment_date = models.DateField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return self.profile.user.username