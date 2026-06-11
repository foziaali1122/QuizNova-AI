from django.db import models
from django.contrib.auth.models import User

class Quiz(models.Model):

    teacher = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        default=""
    )

    timer = models.IntegerField(
        default=10
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Quiz"
        verbose_name_plural = "Create Quiz"


class Question(models.Model):

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE
    )

    question = models.TextField()

    option1 = models.CharField(
        max_length=200
    )

    option2 = models.CharField(
        max_length=200
    )

    option3 = models.CharField(
        max_length=200
    )

    option4 = models.CharField(
        max_length=200
    )

    correct_answer = models.CharField(
        max_length=200
    )

    def __str__(self):
        return self.question

    class Meta:
        verbose_name = "Question"
        verbose_name_plural = "Quiz Questions"


class Result(models.Model):

    teacher = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    student_name = models.CharField(
        max_length=100
    )

    contact = models.CharField(
        max_length=20
    )

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    score = models.IntegerField()

    total = models.IntegerField()

    def __str__(self):
        return self.student_name

    class Meta:
        verbose_name = "Student Result"
        verbose_name_plural = "Students Results"