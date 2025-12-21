from django.contrib import admin
from .models import Student, Subject, Attendance, UserProfile, Faculty

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'created_at')
    list_filter = ('role', 'created_at')
    search_fields = ('user__username', 'user__email')

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('name', 'employee_id', 'department', 'email')
    list_filter = ('department',)
    search_fields = ('name', 'employee_id', 'email')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_no', 'class_name', 'email')
    list_filter = ('class_name',)
    search_fields = ('name', 'roll_no', 'email')

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'faculty', 'class_name')
    list_filter = ('faculty', 'class_name')
    search_fields = ('code', 'name')

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'date', 'status')
    list_filter = ('subject', 'date', 'status')
    search_fields = ('student__name', 'student__roll_no', 'subject__code')
    date_hierarchy = 'date'
