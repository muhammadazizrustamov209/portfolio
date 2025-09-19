from django.contrib import admin

# Register your models here.
from .models import Student, Course, Teacher, Article

admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Teacher)
admin.site.register(Article)

