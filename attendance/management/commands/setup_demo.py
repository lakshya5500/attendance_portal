from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from attendance.models import UserProfile, Faculty, Student, Subject, Attendance
from datetime import date, timedelta
import random

class Command(BaseCommand):
    help = 'Setup demo data for the attendance portal'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Setting up demo data...'))

        # Create demo admin/faculty user
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_user(
                username='admin',
                email='admin@example.com',
                password='password123',
                first_name='Dr.',
                last_name='Kumar'
            )
            # Create user profile
            UserProfile.objects.create(user=admin_user, role='admin')

            # Create faculty profile
            Faculty.objects.create(
                user=admin_user,
                name='Dr. Kumar',
                employee_id='FAC001',
                department='Computer Science',
                email='admin@example.com'
            )
            self.stdout.write(self.style.SUCCESS('Created admin user: admin / password123'))

        # Create demo student user
        if not User.objects.filter(username='student').exists():
            student_user = User.objects.create_user(
                username='student',
                email='student@example.com',
                password='password123',
                first_name='John',
                last_name='Doe'
            )
            # Create user profile
            UserProfile.objects.create(user=student_user, role='student')

            # Create student profile
            Student.objects.create(
                user=student_user,
                name='John Doe',
                roll_no='STU001',
                class_name='B.Tech-CS-1',
                email='student@example.com'
            )
            self.stdout.write(self.style.SUCCESS('Created student user: student / password123'))

        # Create sample subjects
        try:
            faculty = Faculty.objects.first()
            if faculty:
                if not Subject.objects.filter(code='CS101').exists():
                    Subject.objects.create(
                        code='CS101',
                        name='Python Programming',
                        faculty=faculty,
                        class_name='B.Tech-CS-1'
                    )

                if not Subject.objects.filter(code='CS102').exists():
                    Subject.objects.create(
                        code='CS102',
                        name='Data Structures',
                        faculty=faculty,
                        class_name='B.Tech-CS-1'
                    )

                self.stdout.write(self.style.SUCCESS('Created sample subjects'))
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Could not create subjects: {e}'))

        # Create sample attendance records
        try:
            student = Student.objects.first()
            subjects = Subject.objects.all()

            if student and subjects.exists():
                for subject in subjects:
                    for i in range(30):
                        attendance_date = date.today() - timedelta(days=i)
                        status = random.choice(['P', 'A'])
                        Attendance.objects.get_or_create(
                            student=student,
                            subject=subject,
                            date=attendance_date,
                            defaults={'status': status}
                        )

                self.stdout.write(self.style.SUCCESS('Created sample attendance records'))
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Could not create attendance records: {e}'))

        self.stdout.write(self.style.SUCCESS('✓ Demo data setup completed!'))
        self.stdout.write('\nDemo Credentials:')
        self.stdout.write('Admin/Faculty: username=admin, password=password123')
        self.stdout.write('Student: username=student, password=password123')

