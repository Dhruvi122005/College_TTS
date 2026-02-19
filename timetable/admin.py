from django.contrib import admin

# Register your models here.
from .models import Course, Teacher, Room, Timetable
admin.site.register(Course)
admin.site.register(Teacher)
admin.site.register(Room)
admin.site.register(Timetable)
