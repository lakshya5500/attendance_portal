from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from attendance.models import UserProfile, Student, Faculty


class Command(BaseCommand):
    help = 'Check and display all users and their profiles in the database'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=== CHECKING DATABASE ===\n'))

        # Check all users
        users = User.objects.all()
        self.stdout.write(self.style.SUCCESS(f'\n--- Total Users: {users.count()} ---'))

        if users.count() == 0:
            self.stdout.write(self.style.WARNING('No users found in database!'))
            return

        for user in users:
            self.stdout.write(f'\nUsername: {user.username}')
            self.stdout.write(f'  Email: {user.email}')
            self.stdout.write(f'  Is Staff: {user.is_staff}')
            self.stdout.write(f'  Is Active: {user.is_active}')

            # Check UserProfile
            try:
                profile = user.profile
                self.stdout.write(self.style.SUCCESS(f'  ✓ UserProfile: Role = {profile.role}'))
            except UserProfile.DoesNotExist:
                self.stdout.write(self.style.ERROR(f'  ✗ UserProfile: NOT FOUND'))

            # Check Student Profile
            try:
                student = user.student_profile
                self.stdout.write(self.style.SUCCESS(f'  ✓ Student: {student.name} (Roll: {student.roll_no})'))
            except Student.DoesNotExist:
                self.stdout.write(f'  - Student: Not linked')

            # Check Faculty Profile
            try:
                faculty = user.faculty_profile
                self.stdout.write(self.style.SUCCESS(f'  ✓ Faculty: {faculty.name} (ID: {faculty.employee_id})'))
            except Faculty.DoesNotExist:
                self.stdout.write(f'  - Faculty: Not linked')

        # Check subjects
        from attendance.models import Subject
        subjects = Subject.objects.all()
        self.stdout.write(self.style.SUCCESS(f'\n--- Total Subjects: {subjects.count()} ---'))
        for subject in subjects:
            self.stdout.write(f'  - {subject.code}: {subject.name}')

        # Check students
        students = Student.objects.all()
        self.stdout.write(self.style.SUCCESS(f'\n--- Total Students: {students.count()} ---'))
        for student in students:
            self.stdout.write(f'  - {student.name} (Roll: {student.roll_no}, Class: {student.class_name})')

        self.stdout.write(self.style.SUCCESS('\n=== DATABASE CHECK COMPLETE ===\n'))

