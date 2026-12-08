from django.db import models
from django.contrib.auth.models import User


class ResumeProject(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    technologies = models.CharField(max_length=500)

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class WorkExperience(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    company = models.CharField(max_length=200)

    job_title = models.CharField(max_length=200)

    duration = models.CharField(max_length=100)

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.job_title} - {self.company}"


class ResumeSkill(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    skill = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.skill