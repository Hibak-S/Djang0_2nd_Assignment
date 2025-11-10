from django.urls import path
from .views import (
    RecordListView,
    RecordDetailView,
    RecordCreateView,
    RecordUpdateView,
    RecordDeleteView
)

urlpatterns = [
    # Read (List)
    path('', RecordListView.as_view(), name='record_list'),
    
    # Create
    path('create/', RecordCreateView.as_view(), name='record_create'),
    
    # Read (Detail)
    path('record/<int:pk>/', RecordDetailView.as_view(), name='record_detail'),
    
    # Update
    path('update/<int:pk>/', RecordUpdateView.as_view(), name='record_update'),
    
    # Delete
    path('delete/<int:pk>/', RecordDeleteView.as_view(), name='record_delete'),
]