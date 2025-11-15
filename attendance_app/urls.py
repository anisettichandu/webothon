from django.urls import path
from . import views

urlpatterns = [
    path('api/add-student/', views.api_add_student),
    path('api/students/', views.api_get_students),
    path('api/mark-attendance/', views.api_mark_attendance),
    path('api/attendance/', views.api_get_attendance),
]

