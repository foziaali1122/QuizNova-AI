from django.contrib import admin
from django.urls import path, include
from django.contrib import admin

admin.site.site_header = (
"QuizNova AI Teacher Panel"
)

admin.site.site_title = (
"QuizNova AI"
)

admin.site.index_title = (
"Teacher Dashboard"
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('quiz_app.urls')),
]