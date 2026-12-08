from django.db import models


class Resume(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    resume_file = models.FileField(upload_to='resumes/')
    extracted_text = models.TextField(blank=True)
    ats_score = models.FloatField(null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name