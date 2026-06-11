from django.shortcuts import render
from .models import Quiz, Question, Result
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
import openpyxl
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from django.contrib.auth.models import Permission
from django.contrib.auth import (
    authenticate,
    login,
    logout
)

from django.contrib.auth.models import User
from django.shortcuts import (
    render,
    redirect
)


def home(request):

    quizzes = Quiz.objects.filter(
    teacher__isnull=False
)

    return render(
        request,
        'home.html',
        {
            'quizzes': quizzes
        }
    )


def quiz_start(request, id):

    quiz = Quiz.objects.get(id=id)

    total_questions = Question.objects.filter(
        quiz=quiz
    ).count()

    return render(
        request,
        'quiz_start.html',
        {
            'quiz': quiz,
            'total_questions': total_questions
        }
    )


def student_info(request, id):

    quiz = Quiz.objects.get(id=id)

    return render(
        request,
        'student_info.html',
        {
            'quiz': quiz
        }
    )


def quiz_page(request, id):

    quiz = Quiz.objects.get(id=id)

    questions = Question.objects.filter(
        quiz=quiz
    )

    student_name = request.GET.get(
        'student_name'
    )

    contact = request.GET.get(
        'contact'
    )

    return render(
        request,
        'quiz.html',
        {
            'quiz': quiz,
            'questions': questions,
            'student_name': student_name,
            'contact': contact
        }
    )


def result_page(request):

    score = 0
    incorrect = 0
    skipped = 0
    percentage = 0
    total = 0

    if request.method == "POST":

        student_name = request.POST.get(
            'student_name'
        )

        contact = request.POST.get(
            'contact'
        )

        quiz_id = request.POST.get(
            'quiz_id'
        )

        quiz = Quiz.objects.get(
            id=quiz_id
        )

        already_attempted = (
        Result.objects.filter(
            contact=contact,
            quiz=quiz
        ).exists()
        )

        if already_attempted:

            return HttpResponse(
                "You already attempted this quiz."
            )

        total = int(
            request.POST.get(
                'total'
            )
        )

        for key in request.POST:

            if key.startswith(
                'question_'
            ):

                student_answer = (
                    request.POST.get(
                        key
                    )
                )

                question_id = key.replace(
                    'question_',
                    ''
                )

                correct_answer = (
                    request.POST.get(
                        f'correct_question_{question_id}'
                    )
                )

                if not student_answer:
                    skipped += 1

                elif (
                    student_answer
                    == correct_answer
                ):
                    score += 1

                else:
                    incorrect += 1

        percentage = round(
            (score / total) * 100
        )

        if percentage >= 90:
            grade = "Excellent"

        elif percentage >= 70:
            grade = "Good"

        elif percentage >= 50:
            grade = "Pass"

        else:
            grade = "Fail"

        Result.objects.create(
        teacher=quiz.teacher,
        student_name=student_name,
        contact=contact,
        quiz=quiz,
        score=score,
        total=total
    )
    return render(
        request,
        'result.html',
        {
            'score': score,
            'incorrect': incorrect,
            'skipped': skipped,
            'total': total,
            'percentage': percentage,
            "grade": grade
        }
    )


@login_required(
    login_url='/teacher-login/'
)
def teacher_dashboard(request):

    search = request.GET.get(
        'search'
    )

    results = Result.objects.filter(
    teacher=request.user
)

    if search:
        results = results.filter(
            student_name__icontains=search
        )

    ranked_results = []

    previous_score = None
    current_position = 0

    for student in results:

        if student.score != previous_score:
            current_position += 1

        if current_position == 1:
            position = "1st Position"

        elif current_position == 2:
            position = "2nd Position"

        elif current_position == 3:
            position = "3rd Position"

        else:
            position = "Pass"

        ranked_results.append({
            'position': position,
            'student': student
        })

        previous_score = student.score

    total_students = Result.objects.filter(
    teacher=request.user
    ).count()

    total_quizzes = Quiz.objects.filter(
    teacher=request.user
    ).count()

    highest_score = 0
    lowest_score = 0
    average_score = 0
    total_attempts = Result.objects.count()

    if results.exists():

        highest_score = (
            results.order_by(
                '-score'
            ).first().score
        )

        lowest_score = (
            results.order_by(
                'score'
            ).first().score
        )

        average_score = round(
            sum(
                student.score
                for student in results
            ) / results.count(),
            1
        )

    return render(
        request,
        'teacher_dashboard.html',
        {
            'ranked_results':
            ranked_results,

            'total_students':
            total_students,

            'total_quizzes':
            total_quizzes,

            'highest_score':
            highest_score,

            'lowest_score':
            lowest_score,

            'average_score':
            average_score,

            'total_attempts':
            total_attempts,
        }
    )


@login_required(
    login_url='/teacher-login/'
)
def export_results(request):

    results = Result.objects.filter(
    teacher=request.user
    ).order_by('-score')
    
    workbook = openpyxl.Workbook()

    sheet = workbook.active

    sheet.title = "Quiz Results"

    headers = [
        'Position',
        'Student Name',
        'Contact',
        'Obtained Marks',
        'Total Marks'
    ]

    sheet.append(headers)

    previous_score = None
    current_position = 0

    for student in results:

        if student.score != previous_score:
            current_position += 1

        if current_position == 1:
            position = "1st Position"

        elif current_position == 2:
            position = "2nd Position"

        elif current_position == 3:
            position = "3rd Position"

        else:
            position = "Pass"

        sheet.append([
            position,
            student.student_name,
            student.contact,
            student.score,
            student.total
        ])

        previous_score = student.score

    response = HttpResponse(
        content_type=
        'application/ms-excel'
    )

    response[
        'Content-Disposition'
    ] = (
        'attachment; '
        'filename=students_results.xlsx'
    )

    workbook.save(response)

    return response


def teacher_signup(request):

    message = ""

    if request.method == "POST":

        username = request.POST.get(
            'username'
        )

        email = request.POST.get(
            'email'
        )

        password = request.POST.get(
            'password'
        )

        confirm_password = request.POST.get(
            'confirm_password'
        )

        if password != confirm_password:

            message = (
                "Passwords do not match"
            )

        elif User.objects.filter(
            username=username
        ).exists():

            message = (
                "Username already exists"
            )

        else:

            user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

            user.is_staff = True
            user.save()

            permissions = Permission.objects.filter(
                codename__in=[
                    'add_quiz',
                    'change_quiz',
                    'delete_quiz',
                    'view_quiz',

                    'add_question',
                    'change_question',
                    'delete_question',
                    'view_question',

                    'view_result'
                ]
            )

            user.user_permissions.set(
                    permissions
            )
            

            login(
                request,
                user
            )

            return redirect(
                '/teacher/'
            )

    return render(
        request,
        'teacher_signup.html',
        {
            'message': message
        }
    )

def teacher_login(request):

    message = ""

    if request.method == "POST":

        username = request.POST.get(
            'username'
        )

        password = request.POST.get(
            'password'
        )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect(
                '/teacher/'
            )

        else:
            message = (
                "Invalid Username or Password"
            )

    return render(
        request,
        'teacher_login.html',
        {
            'message': message
        }
    )


def teacher_logout(request):

    logout(request)

    return redirect(
        '/teacher-login/'
    )