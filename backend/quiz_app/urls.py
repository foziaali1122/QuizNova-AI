from django.urls import path
from . import views

urlpatterns = [

    path('', views.home),

    path(
        'teacher-login/',
        views.teacher_login
    ),

    path(
        'teacher-signup/',
        views.teacher_signup
    ),

    path(
        'teacher/',
        views.teacher_dashboard
    ),

    path(
        'teacher-logout/',
        views.teacher_logout
    ),

    path(
        'quiz/<int:id>/',
        views.quiz_start
    ),

    path(
        'quiz/<int:id>/student-info/',
        views.student_info
    ),

    path(
        'quiz/<int:id>/start/',
        views.quiz_page
    ),

    path(
        'result/',
        views.result_page
    ),

    path(
        'export-results/',
        views.export_results
    ),
]