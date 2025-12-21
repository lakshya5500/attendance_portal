from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout, authenticate, login
from django.contrib import messages
from django.http import HttpResponse
from .models import Student, Faculty, Subject, Attendance, UserProfile, ROLE_CHOICES
from .forms import AttendanceForm
from datetime import date, timedelta
import pandas as pd
import io
import random
import string


def generate_captcha():
    """Generate a 4-digit alphanumeric CAPTCHA (uppercase letters and digits)"""
    characters = string.ascii_uppercase + string.digits  # A-Z and 0-9
    return ''.join(random.choice(characters) for _ in range(4))


def custom_login(request):
    """Custom login view that handles role-based login with CAPTCHA for students"""
    if request.user.is_authenticated:
        # Redirect to appropriate dashboard if already logged in
        try:
            profile = request.user.profile
            if profile.role == 'admin':
                return redirect('admin_dashboard')
            else:
                return redirect('student_dashboard')
        except (UserProfile.DoesNotExist, Exception):
            return redirect('login')

    # Generate CAPTCHA for GET requests (page load) and for student login
    if request.method == 'GET':
        captcha = generate_captcha()
        request.session['captcha'] = captcha
        context = {'captcha': captcha}
        return render(request, 'login.html', context)

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user_type = request.POST.get('user_type')
        captcha_input = request.POST.get('captcha', '').upper()

        # CAPTCHA validation only for student login
        if user_type == 'student':
            stored_captcha = request.session.get('captcha', '')
            if not captcha_input or captcha_input != stored_captcha:
                messages.error(request, 'Invalid CAPTCHA. Please try again.')
                # Generate new CAPTCHA for retry
                new_captcha = generate_captcha()
                request.session['captcha'] = new_captcha
                return render(request, 'login.html', {
                    'username': username,
                    'user_type': user_type,
                    'captcha': new_captcha,
                    'captcha_error': True
                })

        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Check if user has a profile
            try:
                profile = user.profile
                if profile.role == user_type:
                    login(request, user)
                    # Clear CAPTCHA from session after successful login
                    if 'captcha' in request.session:
                        del request.session['captcha']
                    if user_type == 'admin':
                        return redirect('admin_dashboard')
                    else:
                        return redirect('student_dashboard')
                else:
                    messages.error(request, f'This account is not registered as {user_type}.')
            except UserProfile.DoesNotExist:
                messages.error(request, 'User profile not found. Please contact administrator.')
            except Exception as e:
                messages.error(request, f'Database error: {str(e)}. Please run: python manage.py migrate')
        else:
            messages.error(request, 'Invalid username or password.')

        # Generate new CAPTCHA for retry (student only)
        if user_type == 'student':
            new_captcha = generate_captcha()
            request.session['captcha'] = new_captcha
            return render(request, 'login.html', {
                'username': username,
                'user_type': user_type,
                'captcha': new_captcha
            })
        else:
            # Faculty/admin - no CAPTCHA needed
            return render(request, 'login.html', {})


@login_required
def admin_dashboard(request):
    """Dashboard for Admin/Faculty"""
    try:
        profile = request.user.profile
        if profile.role != 'admin':
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('student_dashboard')
    except UserProfile.DoesNotExist:
        messages.error(request, 'User profile not found.')
        return redirect('login')

    # Get faculty information
    try:
        faculty = request.user.faculty_profile
        subjects = Subject.objects.filter(faculty=faculty)
        total_students = Student.objects.count()
        total_subjects = subjects.count()
        attendance_records = Attendance.objects.filter(subject__faculty=faculty).count()

        context = {
            'faculty': faculty,
            'subjects': subjects,
            'total_students': total_students,
            'total_subjects': total_subjects,
            'attendance_records': attendance_records,
        }
    except Faculty.DoesNotExist:
        context = {'message': 'Faculty profile not found.'}

    return render(request, 'admin_dashboard.html', context)


@login_required
def student_dashboard(request):
    """Dashboard for Students"""
    try:
        profile = request.user.profile
        if profile.role != 'student':
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('admin_dashboard')
    except UserProfile.DoesNotExist:
        messages.error(request, 'User profile not found.')
        return redirect('login')

    # Get student information
    try:
        student = request.user.student_profile
        subjects = Subject.objects.all()

        # Get recent attendance records
        attendance_records = Attendance.objects.filter(student=student).select_related('subject').order_by('-date')[:10]

        # Calculate average attendance percentage
        total_attendance = Attendance.objects.filter(student=student)
        total_classes = total_attendance.count()
        present_classes = total_attendance.filter(status='P').count()
        average_attendance = (present_classes / total_classes * 100) if total_classes > 0 else 0

        context = {
            'student': student,
            'subjects': subjects,
            'attendance_records': attendance_records,
            'average_attendance': round(average_attendance, 2),
        }
    except Student.DoesNotExist:
        context = {'message': 'Student profile not found.'}

    return render(request, 'student_dashboard.html', context)


@login_required
def student_mark_attendance(request):
    """Students mark their own attendance"""
    try:
        profile = request.user.profile
        if profile.role != 'student':
            messages.error(request, 'Only students can mark their own attendance.')
            return redirect('admin_dashboard')
    except UserProfile.DoesNotExist:
        return redirect('login')

    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('student_dashboard')

    # Get all subjects for this student
    subjects = Subject.objects.all()

    if request.method == 'POST':
        subject_id = request.POST.get('subject')
        attendance_date = request.POST.get('date', date.today())

        try:
            subject = Subject.objects.get(id=subject_id)
            status = 'P' if request.POST.get('status') == 'present' else 'A'

            # Check if already marked for today
            existing = Attendance.objects.filter(
                student=student,
                subject=subject,
                date=attendance_date
            ).first()

            if existing:
                messages.warning(request, f'Attendance already marked for {subject.code} on {attendance_date}')
            else:
                Attendance.objects.create(
                    student=student,
                    subject=subject,
                    date=attendance_date,
                    status=status
                )
                messages.success(request, f'Attendance marked successfully for {subject.code}')

            return redirect('student_mark_attendance')
        except Subject.DoesNotExist:
            messages.error(request, 'Subject not found.')

    context = {
        'subjects': subjects,
        'today': date.today(),
    }
    return render(request, 'student_mark_attendance.html', context)


@login_required
def mark_attendance(request, subject_id):
    """Faculty marks attendance for students in a subject"""
    try:
        profile = request.user.profile
        if profile.role != 'admin':
            messages.error(request, 'Only faculty can mark attendance.')
            return redirect('student_dashboard')
    except UserProfile.DoesNotExist:
        return redirect('login')

    try:
        faculty = request.user.faculty_profile
        subject = Subject.objects.get(id=subject_id, faculty=faculty)
    except (Faculty.DoesNotExist, Subject.DoesNotExist):
        messages.error(request, 'Subject not found or you do not have permission.')
        return redirect('admin_dashboard')

    students = Student.objects.filter(class_name=subject.class_name)

    if request.method == 'POST':
        for student in students:
            status = 'P' if request.POST.get(f'student_{student.id}') else 'A'
            Attendance.objects.update_or_create(
                student=student,
                subject=subject,
                date=date.today(),
                defaults={'status': status}
            )
        messages.success(request, 'Attendance marked successfully.')
        return redirect('admin_dashboard')

    form = AttendanceForm(students)
    return render(request, 'attendance_form.html', {'form': form, 'subject': subject})


@login_required
def view_attendance(request, subject_id):
    """View attendance records for a subject - Faculty only"""
    try:
        profile = request.user.profile
        if profile.role != 'admin':
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('student_dashboard')
    except UserProfile.DoesNotExist:
        return redirect('login')

    try:
        faculty = request.user.faculty_profile
        subject = Subject.objects.get(id=subject_id, faculty=faculty)
    except (Faculty.DoesNotExist, Subject.DoesNotExist):
        messages.error(request, 'Subject not found.')
        return redirect('admin_dashboard')

    # Get all students in this subject's class
    students = Student.objects.filter(class_name=subject.class_name).order_by('name')

    # Get attendance records for this subject
    attendance_records = Attendance.objects.filter(subject=subject).select_related('student').order_by('-date', 'student__name')

    # Apply filters if provided
    student_filter = request.GET.get('student')
    date_filter = request.GET.get('date')
    status_filter = request.GET.get('status')

    if student_filter:
        attendance_records = attendance_records.filter(student_id=student_filter)

    if date_filter:
        attendance_records = attendance_records.filter(date=date_filter)

    if status_filter:
        attendance_records = attendance_records.filter(status=status_filter)

    context = {
        'subject': subject,
        'records': attendance_records,
        'students': students,
        'all_subjects': Subject.objects.filter(faculty=faculty),
    }
    return render(request, 'view_attendance.html', context)


@login_required
def student_attendance_report(request):
    """View personal attendance report"""
    try:
        profile = request.user.profile
        if profile.role != 'student':
            messages.error(request, 'Only students can view their attendance.')
            return redirect('admin_dashboard')
    except UserProfile.DoesNotExist:
        return redirect('login')

    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        messages.error(request, 'Student profile not found.')
        return redirect('student_dashboard')

    attendance_records = Attendance.objects.filter(student=student).select_related('subject').order_by('-date')

    # Calculate summary
    total_classes = attendance_records.count()
    present_classes = attendance_records.filter(status='P').count()
    absent_classes = attendance_records.filter(status='A').count()
    percentage = (present_classes / total_classes * 100) if total_classes > 0 else 0

    context = {
        'student': student,
        'records': attendance_records,
        'total_classes': total_classes,
        'present_classes': present_classes,
        'absent_classes': absent_classes,
        'percentage': round(percentage, 2),
    }
    return render(request, 'student_report.html', context)


@login_required
def report(request):
    """General report view (for backward compatibility)"""
    try:
        profile = request.user.profile
        if profile.role == 'admin':
            return redirect('view_attendance')
        else:
            return redirect('student_attendance_report')
    except UserProfile.DoesNotExist:
        return redirect('login')


@login_required
def export_report(request):
    """Export attendance report"""
    try:
        profile = request.user.profile
        if profile.role != 'admin':
            messages.error(request, 'Only faculty can export reports.')
            return redirect('student_dashboard')
    except UserProfile.DoesNotExist:
        return redirect('login')

    try:
        faculty = request.user.faculty_profile
        data = Attendance.objects.filter(subject__faculty=faculty).values(
            'student__name', 'subject__code', 'subject__name', 'date', 'status'
        )
        df = pd.DataFrame(data)

        try:
            import openpyxl
            buffer = io.BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                df.to_excel(writer, index=False)
            buffer.seek(0)
            response = HttpResponse(buffer.getvalue(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
            response['Content-Disposition'] = 'attachment; filename=attendance_report.xlsx'
            return response
        except ModuleNotFoundError:
            response = HttpResponse(content_type='text/csv')
            response['Content-Disposition'] = 'attachment; filename=attendance_report.csv'
            df.to_csv(response, index=False)
            return response
    except Faculty.DoesNotExist:
        messages.error(request, 'Faculty profile not found.')
        return redirect('admin_dashboard')


def logout_view(request):
    """Logout view"""
    logout(request)
    return redirect('login')
