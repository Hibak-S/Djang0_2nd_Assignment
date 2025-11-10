from django.db import models
from django.urls import reverse

# Create your models here.

class AttendanceRecord(models.Model):
    # As requested:
    student_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20)
    is_present = models.BooleanField(default=False)
    date = models.DateField()

    class Meta:
        # This ensures a student can only have one record per day
        unique_together = ('student_id', 'date')

    def __str__(self):
        status = "Present" if self.is_present else "Absent"
        return f"{self.student_name} ({self.student_id}) - {self.date} - {status}"
    
    def get_absolute_url(self):
        # This helps redirect after creating/updating
        return reverse('record_list')