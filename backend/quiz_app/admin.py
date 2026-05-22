from django.contrib import admin
from .models import Quiz, Question, Result
from django.contrib import admin

admin.site.site_header = "AI Quiz Pro Teacher Panel"
admin.site.site_title = "AI Quiz Pro"
admin.site.index_title = "Manage Your Quiz System"


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'teacher'
    )

    def save_model(
        self,
        request,
        obj,
        form,
        change
    ):

        if not obj.teacher:
            obj.teacher = request.user

        super().save_model(
            request,
            obj,
            form,
            change
        )


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):

    list_display = (
        'question',
        'quiz',
        'correct_answer'
    )


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):

    list_display = (
        'student_name',
        'quiz',
        'teacher',
        'score',
        'total'
    )