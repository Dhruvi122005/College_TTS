from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('register/', views.user_registration_view, name='user_registration'),
    path('upload-documents/', views.upload_documents_view, name='upload_documents'),
    path('edit-profile/', views.edit_profile_view, name='edit_profile'),
]

# accounts/urls.py
#from django.urls import path
#from . import views

#urlpatterns = [
    #path('signup/', views.signup_view, name='signup'),
    #path('login/', views.login_view, name='login'),
    #path('logout/', views.logout_view, name='logout'),
    #path('profile/', views.profile_view, name='profile'),
    #path('edit-profile/', views.edit_profile, name='edit_profile'),
    #path('upload-documents/', views.upload_document, name='upload_documents'),
#]
