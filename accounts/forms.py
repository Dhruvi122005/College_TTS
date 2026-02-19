from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserRegistration, DocumentTrack

class SignUpForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add CSS classes and IDs to password fields for toggle
        self.fields['password1'].widget.attrs.update({'class': 'password-input', 'id': 'id_password1'})
        self.fields['password2'].widget.attrs.update({'class': 'password-input', 'id': 'id_password2'})
        self.fields['username'].widget.attrs.update({'class': 'username-input', 'id': 'id_username'})
        self.fields['email'].widget.attrs.update({'class': 'email-input', 'id': 'id_email'})
        
class UserRegistrationForm(forms.ModelForm):
    class Meta:
        model = UserRegistration
        exclude = ['user']

class DocumentUploadForm(forms.ModelForm):
    class Meta:
        model = DocumentTrack
        fields = ['document_name', 'uploaded_file']