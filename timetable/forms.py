from django import forms
from .models import Course, Teacher, Room, Timetable

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = '__all__'

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = '__all__'

class TimetableForm(forms.ModelForm):
    class Meta:
        model = Timetable
        fields = '__all__'
