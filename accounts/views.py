from django.shortcuts import render,redirect

# Create your views here.
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, PasswordResetForm
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, UserRegistrationForm, DocumentUploadForm
from .models import UserRegistration, DocumentTrack
from django.contrib import messages

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('user_registration')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('timetable')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def forgot_password_view(request):
    if request.method == 'POST':
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            form.save(request=request)
            messages.success(request, "Check your email for password reset.")
            return redirect('login')
    else:
        form = PasswordResetForm()
    return render(request, 'accounts/forgot_password.html', {'form': form})

@login_required
def user_registration_view(request):
    try:
        instance = request.user.userregistration
    except:
        instance = None

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST, instance=instance)
        if form.is_valid():
            reg = form.save(commit=False)
            reg.user = request.user
            reg.save()
            return redirect('upload_documents')
    else:
        form = UserRegistrationForm(instance=instance)

    return render(request, 'accounts/user_registration.html', {'form': form})

@login_required
def upload_documents_view(request):
    if request.method == 'POST':
        form = DocumentUploadForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.user = request.user
            doc.save()
    else:
        form = DocumentUploadForm()

    documents = DocumentTrack.objects.filter(user=request.user)
    return render(request, 'accounts/upload_documents.html', {'form': form, 'documents': documents})

@login_required
def edit_profile_view(request):
    return user_registration_view(request)  # reuse