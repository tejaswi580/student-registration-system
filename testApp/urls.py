from django.urls import path
from .views import (
    register_view,
    students_view,
    update_view,
    delete_view
)

urlpatterns = [
    path('', register_view, name='register'),
    path('students/', students_view, name='students'),
    path('update/<int:id>/', update_view, name='update'),
    path('delete/<int:id>/', delete_view, name='delete'),
]