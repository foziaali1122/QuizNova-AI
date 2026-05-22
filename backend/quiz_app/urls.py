from django.urls import path
from . import views

urlpatterns = [

    # STUDENT SIDE
    path(
        '',
        views.home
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

    # TEACHER SIDE
    path(
        'teacher/',
        views.teacher_login
    ),

    path(
        'dashboard/',
        views.teacher_dashboard
    ),

    path(
        'logout/',
        views.teacher_logout
    ),

    path(
        'export-results/',
        views.export_results
    ),
]