from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('login/', views.custom_login, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Admin/Faculty Dashboard
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # Student Dashboard
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),

    # Attendance Management
    path('mark-attendance/', views.student_mark_attendance, name='student_mark_attendance'),
    path('attendance/<int:subject_id>/', views.mark_attendance, name='mark_attendance'),
    path('attendance-records/<int:subject_id>/', views.view_attendance, name='view_attendance'),

    # Reports
    path('report/', views.report, name='report'),
    path('student-report/', views.student_attendance_report, name='student_attendance_report'),
    path('export/report/', views.export_report, name='export_report'),

    # Legacy dashboard redirect for backward compatibility
    path('dashboard/', views.admin_dashboard, name='dashboard'),
]
