from django.urls import path
from . import views

urlpatterns = [
    path('', views.timetable_list, name='timetable_list'),
    path('create/', views.timetable_create, name='timetable_create'),
    path('update/<int:pk>/', views.timetable_update, name='timetable_update'),
    path('delete/<int:pk>/', views.timetable_delete, name='timetable_delete'),
    path('', views.timetable_view, name='timetable'),
]
