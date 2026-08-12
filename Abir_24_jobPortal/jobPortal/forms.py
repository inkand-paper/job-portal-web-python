from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import *

class CreateUserForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomuserModel
        fields = ('username', 'email', 'display_name', 'user_type')

class AuthForm(AuthenticationForm):
    # AuthenticationForm already contains username and password fields by default.
    # No class Meta is needed here.
    pass

class RecruiterProfileForm(forms.ModelForm):
    class Meta:
        model = RecruiterProfileModel
        fields = '__all__'
        exclude = ['user']

class JobSeekerProfileForm(forms.ModelForm):
    class Meta:
        model = JobSeekerProfileModel
        fields = '__all__'
        exclude = ['user']

class JobPostForm(forms.ModelForm):
    class Meta:
        model = JobPostModel
        fields = '__all__'
        exclude = ['user']

class SkillForm(forms.ModelForm):
    class Meta:
        model = SkillModel
        fields = '__all__'