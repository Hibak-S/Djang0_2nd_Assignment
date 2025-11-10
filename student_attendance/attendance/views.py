from django.shortcuts import render

from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import AttendanceRecord
from .forms import AttendanceForm

# Create your views here.

class RecordListView(ListView):
    model = AttendanceRecord
    template_name = 'attendance/record_list.html'
    context_object_name = 'records' # More intuitive name for the template
    ordering = ['-date', 'student_name'] # Show most recent first

class RecordDetailView(DetailView):
    model = AttendanceRecord
    template_name = 'attendance/record_detail.html'

class RecordCreateView(CreateView):
    model = AttendanceRecord
    form_class = AttendanceForm
    template_name = 'attendance/record_form.html'
    success_url = reverse_lazy('record_list') # Redirect to list view on success

class RecordUpdateView(UpdateView):
    model = AttendanceRecord
    form_class = AttendanceForm
    template_name = 'attendance/record_form.html'
    success_url = reverse_lazy('record_list')

class RecordDeleteView(DeleteView):
    model = AttendanceRecord
    template_name = 'attendance/record_confirm_delete.html'
    success_url = reverse_lazy('record_list')