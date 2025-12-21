#!/usr/bin/env python
"""
Verification script to check if all fixes are working correctly
Run this with: python .\manage.py shell < verify_fixes.py
"""

from django.contrib.auth.models import User
from attendance.models import Student, Subject, UserProfile, Attendance
from datetime import date

print("\n" + "="*60)
print("ATTENDANCE PORTAL - VERIFICATION SCRIPT")
print("="*60 + "\n")

# Check 1: Student user exists
print("✓ Check 1: Verifying student user...")
try:
    student_user = User.objects.get(username='student')
    print(f"  ✓ Student user found: {student_user.username}")
except User.DoesNotExist:
    print("  ✗ Student user NOT found!")

# Check 2: Subjects exist
print("\n✓ Check 2: Verifying subjects...")
subjects = Subject.objects.all()
print(f"  ✓ Total subjects: {subjects.count()}")
if subjects.count() > 0:
    for subject in subjects[:3]:
        print(f"    - {subject.code}: {subject.name}")
else:
    print("  ✗ No subjects found!")

# Check 3: Student profile linked to user
print("\n✓ Check 3: Verifying student profile link...")
try:
    student = Student.objects.get(user__username='student')
    print(f"  ✓ Student profile found: {student.name} ({student.roll_no})")
except Student.DoesNotExist:
    print("  ✗ Student profile NOT linked to user!")

# Check 4: Student can mark attendance
print("\n✓ Check 4: Checking attendance marking...")
try:
    student_user = User.objects.get(username='student')
    student = student_user.student_profile

    # Try to create a test attendance record
    if subjects.count() > 0:
        subject = subjects.first()
        attendance, created = Attendance.objects.get_or_create(
            student=student,
            subject=subject,
            date=date.today(),
            defaults={'status': 'P'}
        )
        if created:
            print(f"  ✓ Test attendance record created successfully")
            print(f"    Student: {student.name}")
            print(f"    Subject: {subject.code}")
            print(f"    Date: {date.today()}")
            print(f"    Status: Present")
        else:
            print(f"  ✓ Attendance record already exists (test skipped)")
except Exception as e:
    print(f"  ✗ Error creating attendance: {e}")

# Check 5: Verify dashboard data
print("\n✓ Check 5: Verifying student dashboard data...")
try:
    student_user = User.objects.get(username='student')
    student = student_user.student_profile
    subjects = Subject.objects.all()
    attendance_records = Attendance.objects.filter(student=student)

    print(f"  ✓ Subjects available: {subjects.count()}")
    print(f"  ✓ Attendance records: {attendance_records.count()}")

    if attendance_records.count() > 0:
        total = attendance_records.count()
        present = attendance_records.filter(status='P').count()
        percentage = (present / total * 100) if total > 0 else 0
        print(f"  ✓ Attendance percentage: {percentage:.2f}%")
except Exception as e:
    print(f"  ✗ Error: {e}")

print("\n" + "="*60)
print("✅ VERIFICATION COMPLETE")
print("="*60 + "\n")

print("Summary:")
print("  1. Navigate to Student Dashboard")
print("  2. Verify subjects are visible")
print("  3. Click 'Mark Attendance' button")
print("  4. Select subject and mark attendance")
print("  5. Check 'My Report' to see marked attendance")
print("\n")

