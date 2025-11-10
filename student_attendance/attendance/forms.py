from django import forms
from .models import AttendanceRecord

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = AttendanceRecord
        fields = ['student_name', 'student_id', 'date', 'is_present']
        # Add a date picker widget for easier input
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }