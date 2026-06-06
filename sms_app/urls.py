# sms_app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing_page'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # Main Dashboard Routes
    path('dashboard/admin/<uuid:user_id>/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/staff/<uuid:user_id>/', views.staff_dashboard, name='staff_dashboard'),
    path('dashboard/student/<uuid:user_id>/', views.student_dashboard, name='student_dashboard'),
    
    # Action Modifiers
    path('admin-panel/edit/<uuid:target_id>/', views.edit_user, name='edit_user'),
    path('admin-panel/delete/<uuid:target_id>/', views.delete_user, name='delete_user'),
    path('admin-panel/section/<int:section_id>/', views.edit_section_handlers, name='edit_section_handlers'),
]