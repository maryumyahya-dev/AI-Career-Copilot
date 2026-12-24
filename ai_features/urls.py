from django.urls import path
from . import views

app_name = 'ai_features'
urlpatterns = [
    path('job-matcher/', views.job_matcher, name='job_matcher'),
    path('resume-analyzer/', views.resume_analyzer, name='resume_analyzer'),
    path('resume-history/', views.resume_history, name='resume_history'),
    path('roadmap/', views.career_roadmap, name='roadmap_generator'),
    path('roadmap/<int:roadmap_id>/', views.roadmap_detail, name='roadmap_detail'),
    path('roadmap/history/', views.roadmap_history, name='roadmap_history'),
    path('skill-gap/', views.skill_gap_analysis, name='skill_gap_analysis'),
    path('skill-gap/history/', views.skill_gap_history, name='skill_gap_history'),
    path('skill-gap/<int:analysis_id>/', views.skill_gap_detail, name='skill_gap_detail'),
    path('mock-interview/', views.mock_interview_start, name='mock_interview_start'),
    path('mock-interview/<int:session_id>/', views.mock_interview_session, name='mock_interview_session'),
    path('mock-interview/history/', views.mock_interview_history, name='mock_interview_history'),
]
