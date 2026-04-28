from django import forms
from .models import ResumeAnalysis


class ResumeAnalysisForm(forms.ModelForm):
    class Meta:
        model = ResumeAnalysis
        fields = ['resume_file', 'job_role']
        widgets = {
            'resume_file': forms.FileInput(attrs={
                'class': 'form-control',
            }),
            'job_role': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter job role',
            }),
        }
