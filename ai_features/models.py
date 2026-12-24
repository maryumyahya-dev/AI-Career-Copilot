from django.db import models
from django.contrib.auth.models import User

# Define role-specific skill requirements
ROLE_REQUIRED_SKILLS = {
    'python_dev': ['python', 'django', 'flask', 'git', 'sql', 'rest apis'],
    'ai_eng': ['python', 'linear algebra', 'machine learning', 'deep learning', 'pytorch', 'tensorflow'],
    'data_sci': ['python', 'pandas', 'numpy', 'statistics', 'matplotlib', 'sql'],
    'web_dev': ['html', 'css', 'javascript', 'react', 'node.js', 'django'],
    'ml_eng': ['python', 'statistics', 'scikit-learn', 'docker', 'mlops', 'data pipelines'],
}

class JobMatcherHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job_description = models.TextField()
    match_percentage = models.IntegerField()
    matching_skills = models.TextField()
    missing_skills = models.TextField()
    recommendations = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class ResumeAnalysis(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='resumes')
    file = models.FileField(upload_to='resumes/')
    score = models.IntegerField()
    feedback = models.TextField()
    missing_sections = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Resume Analysis for {self.user.username} - {self.created_at.strftime('%Y-%m-%d')}"

class CareerRoadmap(models.Model):
    ROLE_CHOICES = [
        ('python_dev', 'Python Developer'),
        ('ai_eng', 'AI Engineer'),
        ('data_sci', 'Data Scientist'),
        ('web_dev', 'Web Developer'),
        ('ml_eng', 'Machine Learning Engineer'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    goal = models.CharField(max_length=50, choices=ROLE_CHOICES)
    roadmap_data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

class SkillGapHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    target_role = models.CharField(max_length=50)
    match_percentage = models.IntegerField()
    matching_skills = models.JSONField()
    missing_skills = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

class MockInterviewSession(models.Model):
    ROLE_CHOICES = [
        ('python_dev', 'Python Developer'),
        ('ai_eng', 'AI Engineer'),
        ('data_sci', 'Data Scientist'),
        ('web_dev', 'Web Developer'),
        ('ml_eng', 'Machine Learning Engineer'),
    ]
    TYPE_CHOICES = [('technical', 'Technical'), ('hr', 'HR'), ('mixed', 'Mixed')]
    DIFFICULTY_CHOICES = [('beginner', 'Beginner'), ('intermediate', 'Intermediate'), ('advanced', 'Advanced')]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES)
    interview_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)

class InterviewQuestion(models.Model):
    session = models.ForeignKey(MockInterviewSession, on_delete=models.CASCADE, related_name='questions')
    question_text = models.TextField()
    user_answer = models.TextField(blank=True, null=True)
    feedback = models.TextField(blank=True, null=True)
    score = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
