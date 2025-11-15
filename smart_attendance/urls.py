from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # 👉 This connects your app URLs
    path('', include('attendance_app.urls')),
]



