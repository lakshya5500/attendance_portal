from django import forms
from .models import Subject

class AttendanceForm(forms.Form):
    def __init__(self, students, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for student in students:
            self.fields[f'student_{student.id}'] = forms.BooleanField(
                label=student.name, required=False
            )
