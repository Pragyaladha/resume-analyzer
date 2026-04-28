from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class ResumeAnalysis(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    resume_file = models.FileField(upload_to='resumes/')
    extracted_text = models.TextField()
    score = models.IntegerField()
    matched_skills = models.TextField()
    missing_skills = models.TextField()
    job_role = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    analysis_result = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.job_role} ({self.created_at.strftime('%Y-%m-%d')})"
