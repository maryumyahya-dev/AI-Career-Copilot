from django import forms
from .models import ResumeAnalysis, MockInterviewSession, InterviewQuestion

class JobMatcherForm(forms.Form):
    job_description = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5}), label="Job Description")

class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = ResumeAnalysis
        fields = ['file']
        widgets = {'file': forms.FileInput(attrs={'class': 'form-control'})}

class RoadmapForm(forms.Form):
    ROLE_CHOICES = [
        ('python_dev', 'Python Developer'),
        ('ai_eng', 'AI Engineer'),
        ('data_sci', 'Data Scientist'),
        ('web_dev', 'Web Developer'),
        ('ml_eng', 'Machine Learning Engineer'),
    ]
    goal = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))

class SkillGapForm(forms.Form):
    ROLE_CHOICES = [
        ('python_dev', 'Python Developer'),
        ('ai_eng', 'AI Engineer'),
        ('data_sci', 'Data Scientist'),
        ('web_dev', 'Web Developer'),
        ('ml_eng', 'Machine Learning Engineer'),
    ]
    target_role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))

class MockInterviewForm(forms.ModelForm):
    class Meta:
        model = MockInterviewSession
        fields = ['role', 'interview_type', 'difficulty']
        widgets = {
            'role': forms.Select(attrs={'class': 'form-control'}),
            'interview_type': forms.Select(attrs={'class': 'form-control'}),
            'difficulty': forms.Select(attrs={'class': 'form-control'}),
        }

class AnswerForm(forms.ModelForm):
    class Meta:
        model = InterviewQuestion
        fields = ['user_answer']
        widgets = {'user_answer': forms.Textarea(attrs={'class': 'form-control', 'rows': 3})}
