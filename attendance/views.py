from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Student, Subject, Attendance
from .forms import AttendanceForm
from datetime import date
import pandas as pd
from django.http import HttpResponse
from django.contrib.auth import logout


@login_required
def dashboard(request):
    subjects = Subject.objects.filter(faculty=request.user)
    return render(request, 'dashboard.html', {'subjects': subjects})

@login_required
def mark_attendance(request, subject_id):
    students = Student.objects.all()
    if request.method == 'POST':
        form = AttendanceForm(students, request.POST)
        if form.is_valid():
            for student in students:
                status = 'P' if form.cleaned_data.get(f'student_{student.id}') else 'A'
                Attendance.objects.create(student=student, subject_id=subject_id, date=date.today(), status=status)
            return redirect('dashboard')
    else:
        form = AttendanceForm(students)
    return render(request, 'attendance_form.html', {'form': form, 'subject_id': subject_id})

@login_required
def report(request):
    attendance_records = Attendance.objects.all().select_related('student', 'subject')
    return render(request, 'report.html', {'records': attendance_records})

@login_required
def export_report(request):
    data = Attendance.objects.all().values('student__name', 'subject__name', 'date', 'status')
    df = pd.DataFrame(data)
    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename=report.xlsx'
    df.to_excel(response, index=False)
    return response


def logout_view(request):
    """Explicit logout view that works on GET/POST and redirects to the login page."""
    logout(request)
    return redirect('login')
