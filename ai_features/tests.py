import io
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from ai_features.models import ResumeAnalysis, SkillGapHistory

class ResumeAnalyzerTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client = Client()
        self.client.login(username='testuser', password='password')

    def test_invalid_file_extension(self):
        file = SimpleUploadedFile("resume.txt", b"not a pdf", content_type="text/plain")
        response = self.client.post(reverse('ai_features:resume_analyzer'), {'file': file})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Only PDF files are allowed")

    def test_unauthenticated_access(self):
        self.client.logout()
        response = self.client.get(reverse('ai_features:resume_analyzer'))
        self.assertEqual(response.status_code, 302)

    def test_history_isolation(self):
        # Create analysis for another user
        other_user = User.objects.create_user(username='other', password='password')
        ResumeAnalysis.objects.create(user=other_user, score=80, feedback="Test", missing_sections="None")
        
        response = self.client.get(reverse('ai_features:resume_history'))
        self.assertEqual(len(response.context['analyses']), 0)

    def test_uppercase_pdf_extension(self):
        # Using a very basic dummy content
        file = SimpleUploadedFile("resume.PDF", b"%PDF-1.4", content_type="application/pdf")
        response = self.client.post(reverse('ai_features:resume_analyzer'), {'file': file})
        self.assertNotEqual(response.status_code, 404)

class SkillGapTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client = Client()
        self.client.login(username='testuser', password='password')
        self.user.profile.skills = "python, sql"
        self.user.profile.save()

    def test_skill_gap_logic(self):
        response = self.client.post(reverse('ai_features:skill_gap_analysis'), {'target_role': 'python_dev'})
        self.assertEqual(response.status_code, 302)
        analysis = SkillGapHistory.objects.get(user=self.user)
        self.assertIn('python', analysis.matching_skills)
        self.assertIn('django', analysis.missing_skills)

    def test_empty_profile_skills(self):
        self.user.profile.skills = ""
        self.user.profile.save()
        response = self.client.post(reverse('ai_features:skill_gap_analysis'), {'target_role': 'python_dev'})
        self.assertEqual(response.status_code, 302)
        analysis = SkillGapHistory.objects.latest('created_at')
        self.assertEqual(analysis.match_percentage, 0)
