from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('hola.urls')),
    path('admin/', admin.site.urls),
]