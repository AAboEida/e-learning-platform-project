from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import UserCreationForm
from .models import User

class LoginForm(AuthenticationForm):
    '''Custom login form using email instead of username'''
    class Meta:
        model = User
        fields = ('email', 'password')
        
        widgets = {
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email'}),
            'password': forms.PasswordInput(attrs={'placeholder': 'Enter your password'}),
        }
    


class SignUpForm(UserCreationForm):
    '''Custom sign-up form using email instead of username'''
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'password1', 'password2')
        
        widgets = {
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your email'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'Enter your first name'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Enter your last name'}),
            'password1': forms.PasswordInput(attrs={'placeholder': 'Enter your password'}),
            'password2': forms.PasswordInput(attrs={'placeholder': 'Confirm your password'}),
        }
        
        
class ProfileUpdateForm(forms.ModelForm):
    '''Form for updating user profile information'''
    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name')
        