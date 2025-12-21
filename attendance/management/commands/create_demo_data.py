from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from attendance.models import UserProfile, Student, Faculty, Subject


class Command(BaseCommand):
    help = 'Create demo users and data for testing'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=== CREATING DEMO DATA ===\n'))

        # Create Student User
        try:
            student_user = User.objects.get(username='student')
            self.stdout.write(self.style.WARNING(f'Student user already exists: {student_user.username}'))
        except User.DoesNotExist:
            student_user = User.objects.create_user(
                username='student',
                email='student@example.com',
                password='student123'
            )
            UserProfile.objects.create(user=student_user, role='student')
            Student.objects.create(
                user=student_user,
                name='John Student',
                roll_no='S001',
                class_name='CS-A',
                email='student@example.com'
            )
            self.stdout.write(self.style.SUCCESS('✓ Student user created: student / student123'))

        # Create Faculty User
        try:
            faculty_user = User.objects.get(username='faculty')
            self.stdout.write(self.style.WARNING(f'Faculty user already exists: {faculty_user.username}'))
        except User.DoesNotExist:
            faculty_user = User.objects.create_user(
                username='faculty',
                email='faculty@example.com',
                password='faculty123'
            )
            UserProfile.objects.create(user=faculty_user, role='admin')
            Faculty.objects.create(
                user=faculty_user,
                name='Dr. Faculty',
                employee_id='F001',
                department='Computer Science',
                email='faculty@example.com'
            )
            self.stdout.write(self.style.SUCCESS('✓ Faculty user created: faculty / faculty123'))

        # Create Admin User
        try:
            admin_user = User.objects.get(username='admin')
            self.stdout.write(self.style.WARNING(f'Admin user already exists: {admin_user.username}'))
        except User.DoesNotExist:
            admin_user = User.objects.create_user(
                username='admin',
                email='admin@example.com',
                password='admin123'
            )
            UserProfile.objects.create(user=admin_user, role='admin')
            Faculty.objects.create(
                user=admin_user,
                name='Admin Faculty',
                employee_id='F002',
                department='Administration',
                email='admin@example.com'
            )
            self.stdout.write(self.style.SUCCESS('✓ Admin user created: admin / admin123'))

        # Create Sample Subject
        try:
            subject = Subject.objects.get(code='CS101')
            self.stdout.write(self.style.WARNING(f'Subject already exists: {subject.code}'))
        except Subject.DoesNotExist:
            faculty = Faculty.objects.filter(employee_id='F001').first()
            if faculty:
                Subject.objects.create(
                    code='CS101',
                    name='Introduction to Programming',
                    class_name='CS-A',
                    faculty=faculty
                )
                self.stdout.write(self.style.SUCCESS('✓ Sample subject created: CS101'))

        self.stdout.write(self.style.SUCCESS('\n=== DEMO DATA CREATION COMPLETE ===\n'))
        self.stdout.write(self.style.SUCCESS('Test Credentials:'))
        self.stdout.write(f'  Student:  username="student"    password="student123"')
        self.stdout.write(f'  Faculty:  username="faculty"    password="faculty123"')
        self.stdout.write(f'  Admin:    username="admin"      password="admin123"\n')


