from django.shortcuts import render
from django.http import HttpResponse
from academy.models import Course, Trainer, Student
# Create your views here.

def home(request):
    course = Course.objects.all().count
    trainer  = Trainer.objects.all().count
    student   = Student.objects.all().count
    
    context = {
        'course':course,
        'trainer':trainer,
        'student':student,
    }

    return render(request,"home.html", context)
