from django.core.management.base import BaseCommand
import os


class Command(BaseCommand):
    help = 'Check all HTML templates for content'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=== CHECKING TEMPLATE FILES ===\n'))

        template_dir = os.path.join(os.path.dirname(__file__), '../../templates')

        templates = [
            'admin_dashboard.html',
            'attendance_form.html',
            'base.html',
            'dashboard.html',
            'login.html',
            'report.html',
            'student_dashboard.html',
            'student_report.html',
            'view_attendance.html',
        ]

        total_templates = len(templates)
        empty_templates = []
        filled_templates = []

        for template in templates:
            template_path = os.path.join(template_dir, template)

            if os.path.exists(template_path):
                file_size = os.path.getsize(template_path)
                if file_size > 0:
                    filled_templates.append((template, file_size))
                    self.stdout.write(self.style.SUCCESS(f'✓ {template} ({file_size} bytes)'))
                else:
                    empty_templates.append(template)
                    self.stdout.write(self.style.ERROR(f'✗ {template} (EMPTY)'))
            else:
                self.stdout.write(self.style.ERROR(f'✗ {template} (NOT FOUND)'))

        self.stdout.write(self.style.SUCCESS(f'\n=== SUMMARY ==='))
        self.stdout.write(self.style.SUCCESS(f'Total Templates: {total_templates}'))
        self.stdout.write(self.style.SUCCESS(f'✓ Filled: {len(filled_templates)}'))
        self.stdout.write(self.style.ERROR(f'✗ Empty/Missing: {len(empty_templates)}'))

        if empty_templates:
            self.stdout.write(self.style.ERROR(f'\nEmpty/Missing Templates:'))
            for template in empty_templates:
                self.stdout.write(f'  - {template}')
        else:
            self.stdout.write(self.style.SUCCESS('\n✓ All templates have content!\n'))

