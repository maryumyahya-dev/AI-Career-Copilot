from django import forms
from .models import Profile
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name', 'education', 'degree', 'university', 'skills', 
                  'technical_interests', 'experience', 'career_goals', 
                  'preferred_roles', 'location']
        widgets = {
            'skills': forms.Textarea(attrs={'rows': 3}),
            'technical_interests': forms.Textarea(attrs={'rows': 2}),
            'experience': forms.Textarea(attrs={'rows': 3}),
            'career_goals': forms.Textarea(attrs={'rows': 2}),
        }

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].help_text = ''
        self.fields['username'].validators = []
