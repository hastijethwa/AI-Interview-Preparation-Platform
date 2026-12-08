from django.db import models


class Interview(models.Model):

    candidate_name = models.CharField(
        max_length=200
    )

    job_role = models.CharField(
        max_length=200
    )

    category = models.CharField(
        max_length=100,
        blank=True
    )

    overall_score = models.FloatField(
        null=True,
        blank=True
    )

    overall_feedback = models.TextField(
        blank=True
    )

    interview_data = models.JSONField(
        default=list,
        blank=True
    )

    strengths = models.JSONField(
        default=list,
        blank=True
    )

    areas_for_improvement = models.JSONField(
        default=list,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.candidate_name} - "
            f"{self.job_role} - "
            f"{self.overall_score}"
        )