# sms_app/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.db.models import Q
from .models import UserProfile, ClassSection, StaffDetails, StudentDetails



def landing_page(request):
    return render(request, 'landing_page.html')

def login_view(request):
    error = None
    if request.method == "POST":
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(username=u, password=p)
        if user is not None:
            login(request, user)
            profile = user.profile
            if profile.role == 'admin':
                return redirect('admin_dashboard', user_id=profile.id_uuid)
            elif profile.role == 'staff':
                return redirect('staff_dashboard', user_id=profile.id_uuid)
            elif profile.role == 'student':
                return redirect('student_dashboard', user_id=profile.id_uuid)
        else:
            error = "Invalid Username or Password"
    return render(request, 'login.html', {'error': error})

def register_view(request):
    if request.method == "POST":
        u = request.POST.get('username')
        p = request.POST.get('password')
        r = request.POST.get('role')
        
        if r in ['staff', 'student']:
            user = User.objects.create_user(username=u, password=p)
            profile = UserProfile.objects.create(user=user, role=r)
            
            if r == 'staff':
                StaffDetails.objects.create(profile=profile)
            else:
                StudentDetails.objects.create(profile=profile)
            return redirect('login')
    return render(request, 'register.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def admin_dashboard(request, user_id):
    current_user = get_object_or_404(UserProfile, id_uuid=user_id, role='admin')
    
    if request.method == "POST":
        action = request.POST.get('action')
        if action == 'create_section':
            name = request.POST.get('section_name')
            room = request.POST.get('room_number')
            floor = request.POST.get('floor')
            ClassSection.objects.create(name=name, room_number=room, floor=floor)
            
    all_staff = StaffDetails.objects.all()
    all_students = StudentDetails.objects.all()
    all_sections = ClassSection.objects.all()
    
    context = {
        'admin': current_user, 
        'staff': all_staff, 
        'students': all_students, 
        'sections': all_sections
    }
    return render(request, 'admin_dashboard.html', context)

def staff_dashboard(request, user_id):
    profile = get_object_or_404(UserProfile, id_uuid=user_id, role='staff')
    staff_info = get_object_or_404(StaffDetails, profile=profile)
    
    handled_sections = ClassSection.objects.filter(
        Q(maths_teacher=staff_info) | Q(science_teacher=staff_info) | Q(english_teacher=staff_info)
    )
    students = StudentDetails.objects.filter(assigned_section__in=handled_sections)
    
    context = {
        'staff': staff_info,
        'sections': handled_sections,
        'students': students,
        'student_count': students.count()
    }
    return render(request, 'staff_dashboard.html', context)

def student_dashboard(request, user_id):
    profile = get_object_or_404(UserProfile, id_uuid=user_id, role='student')
    student_info = get_object_or_404(StudentDetails, profile=profile)
    
    context = {
        'student': student_info,
        'section': student_info.assigned_section,
    }
    return render(request, 'student_dashboard.html', context)

def edit_user(request, target_id):
    profile = get_object_or_404(UserProfile, id_uuid=target_id)
    sections = ClassSection.objects.all()
    
    if request.method == "POST":
        profile.user.username = request.POST.get('username')
        profile.user.save()
        
        if profile.role == 'staff':
            staff = profile.staffdetails
            staff.staff_id_code = request.POST.get('staff_id_code')
            staff.department = request.POST.get('department')
            staff.qualification = request.POST.get('qualification')
            staff.phone_number = request.POST.get('phone_number')
            staff.email_address = request.POST.get('email_address')
            staff.gender = request.POST.get('gender')
            staff.blood_group = request.POST.get('blood_group')
            if request.POST.get('date_of_joining'):
                staff.date_of_joining = request.POST.get('date_of_joining')
            staff.save()
            
        elif profile.role == 'student':
            student = profile.studentdetails
            sec_id = request.POST.get('section')
            student.assigned_section = ClassSection.objects.get(id=sec_id) if sec_id else None
            student.roll_number = request.POST.get('roll_number')
            student.parent_name = request.POST.get('parent_name')
            student.parent_phone = request.POST.get('parent_phone')
            student.emergency_contact_name = request.POST.get('emergency_contact_name')
            student.emergency_contact_phone = request.POST.get('emergency_contact_phone')
            student.gender = request.POST.get('gender')
            student.blood_group = request.POST.get('blood_group')
            student.residential_address = request.POST.get('residential_address')
            if request.POST.get('date_of_birth'):
                student.date_of_birth = request.POST.get('date_of_birth')
            student.save()
            
        return redirect('admin_dashboard', user_id=request.user.profile.id_uuid)

    return render(request, 'edit_user.html', {'profile': profile, 'sections': sections})

def edit_section_handlers(request, section_id):
    section = get_object_or_404(ClassSection, id=section_id)
    all_staff = StaffDetails.objects.all()
    
    if request.method == "POST":
        section.maths_teacher = StaffDetails.objects.get(id=request.POST.get('maths_teacher')) if request.POST.get('maths_teacher') else None
        section.science_teacher = StaffDetails.objects.get(id=request.POST.get('science_teacher')) if request.POST.get('science_teacher') else None
        section.english_teacher = StaffDetails.objects.get(id=request.POST.get('english_teacher')) if request.POST.get('english_teacher') else None
        section.save()
        return redirect('admin_dashboard', user_id=request.user.profile.id_uuid)
        
    return render(request, 'edit_section.html', {'section': section, 'all_staff': all_staff})

def delete_user(request, target_id):
    profile = get_object_or_404(UserProfile, id_uuid=target_id)
    admin_uuid = request.user.profile.id_uuid
    profile.user.delete()
    return redirect('admin_dashboard', user_id=admin_uuid)