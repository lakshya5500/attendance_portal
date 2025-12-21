from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = 'Check database tables and show raw SQL data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=== DATABASE TABLE CHECK ===\n'))

        # Get all tables
        with connection.cursor() as cursor:
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()

            self.stdout.write(self.style.SUCCESS(f'Available tables: {len(tables)}'))
            for table in tables:
                self.stdout.write(f'  - {table[0]}')

            # Check auth_user table
            self.stdout.write(self.style.SUCCESS('\n--- auth_user (Users) ---'))
            try:
                cursor.execute("SELECT id, username, email, is_staff, is_active FROM auth_user;")
                users = cursor.fetchall()
                if users:
                    for user in users:
                        self.stdout.write(f'  ID: {user[0]}, Username: {user[1]}, Email: {user[2]}, Staff: {user[3]}, Active: {user[4]}')
                else:
                    self.stdout.write(self.style.WARNING('  No users found!'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'  Error: {e}'))

            # Check attendance_userprofile table
            self.stdout.write(self.style.SUCCESS('\n--- attendance_userprofile (User Profiles) ---'))
            try:
                cursor.execute("SELECT id, user_id, role, created_at FROM attendance_userprofile;")
                profiles = cursor.fetchall()
                if profiles:
                    for profile in profiles:
                        self.stdout.write(f'  ID: {profile[0]}, User ID: {profile[1]}, Role: {profile[2]}, Created: {profile[3]}')
                else:
                    self.stdout.write(self.style.WARNING('  No user profiles found!'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'  Error: {e}'))

            # Check attendance_student table
            self.stdout.write(self.style.SUCCESS('\n--- attendance_student (Students) ---'))
            try:
                cursor.execute("SELECT id, user_id, name, roll_no, class_name, email FROM attendance_student;")
                students = cursor.fetchall()
                if students:
                    for student in students:
                        self.stdout.write(f'  ID: {student[0]}, User ID: {student[1]}, Name: {student[2]}, Roll: {student[3]}, Class: {student[4]}, Email: {student[5]}')
                else:
                    self.stdout.write(self.style.WARNING('  No students found!'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'  Error: {e}'))

            # Check attendance_faculty table
            self.stdout.write(self.style.SUCCESS('\n--- attendance_faculty (Faculty) ---'))
            try:
                cursor.execute("SELECT id, user_id, name, employee_id, department, email FROM attendance_faculty;")
                faculty = cursor.fetchall()
                if faculty:
                    for f in faculty:
                        self.stdout.write(f'  ID: {f[0]}, User ID: {f[1]}, Name: {f[2]}, Emp ID: {f[3]}, Dept: {f[4]}, Email: {f[5]}')
                else:
                    self.stdout.write(self.style.WARNING('  No faculty found!'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'  Error: {e}'))

        self.stdout.write(self.style.SUCCESS('\n=== DATABASE CHECK COMPLETE ===\n'))

