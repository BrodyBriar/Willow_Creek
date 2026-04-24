from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # This line connects your app's URLs to the project
    path('', include('libraryapp.urls')),
]

