from django.contrib import admin
from .models import Course, Trainer, Student


class CourseAdmin(admin.ModelAdmin):
    list_display = ['Course_name', 'Duration']
    search_fields = ('Course_name',)



class TrainerAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'email', 'expertise']
    list_filter = ['first_name', 'expertise']
    search_fields = ['full_name']


class StudentAdmin(admin.ModelAdmin):
    list_display = ['first_name','last_name','Email', 'Enrolled_course', 'trainer', 'is_active']
    list_filter = ['first_name', 'is_active', 'Enrolled_course', 'trainer']
    search_fields = ['full_name', 'is_ative','trainer']



# Register your models here.
admin.site.register(Course,CourseAdmin)
admin.site.register(Trainer,TrainerAdmin)
admin.site.register(Student,StudentAdmin)



