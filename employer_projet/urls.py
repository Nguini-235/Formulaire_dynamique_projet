from django.contrib import admin
from django.urls import path, include   # include permet d’appeler les urls d’une app

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('employer.urls')),  # <-- employer est ton app
]
