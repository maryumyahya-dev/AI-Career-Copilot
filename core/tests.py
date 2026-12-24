from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from accounts.models import Profile

class ProjectVerificationTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client = Client()

    def test_registration(self):
        response = self.client.post(reverse('accounts:register'), {
            'username': 'newuser',
            'password': 'password123',
            'confirm_password': 'password123' 
        })
        # Note: Default UserCreationForm doesn't require confirm_password field explicitly in default structure, 
        # but the view handles standard form.
        self.assertEqual(response.status_code, 200)

    def test_dashboard_access(self):
        self.client.login(username='testuser', password='password')
        response = self.client.get(reverse('dashboard:dashboard'))
        self.assertEqual(response.status_code, 200)

    def test_job_matcher_keyword_logic(self):
        self.client.login(username='testuser', password='password')
        profile = self.user.profile
        profile.skills = "python, django, sql"
        profile.save()
        response = self.client.post(reverse('ai_features:job_matcher'), {
            'job_description': 'Looking for a developer with python and sql skills.'
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "python")
        self.assertContains(response, "sql")
