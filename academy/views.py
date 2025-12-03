from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Trainer,Student
from .forms import StudentForm,TrainerForm, CourseForm
from django.contrib.auth.decorators import login_required, permission_required

# Create your views here.

def courses_list(request):
    course = Course.objects.all()
    context = {
        'course':course,
    }
    return render(request, 'Courses/courses_list.html', context)

@login_required
@permission_required('academy.course_detail', raise_exception=True)
def course_detail(request, id):
    course = get_object_or_404(Course, id=id)
    context = {
        'course':course
    }
    return render(request, 'Courses/course_detail.html', context)


@login_required
@permission_required('academy.edit_course', raise_exception=True)
def edit_course(request, id):
    course = get_object_or_404(Course, id=id)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    form = CourseForm(instance=course)

    context = {
        'form':form,
        'course':course,
    }
    return render(request, 'Courses/edit_course.html', context)

@login_required
@permission_required('academy.delete_course', raise_exception=True)
def delete_course(request, id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    return redirect('course_list')

@login_required
@permission_required('academy.add_course', raise_exception=True)
def add_course(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    form = CourseForm()
    context = {
        'form':form,
    }
    return render(request, 'Courses/add_course.html', context)














#  Trainer Operations 
def trainers_list(request):
    trainer = Trainer.objects.all()
    context = {
        'trainer':trainer
    }
    return render(request, 'Trainer/trainer_list.html', context)


#  Trainer Crud operations 
@login_required
@permission_required('academy.trainer_detail', raise_exception=True)
def trainer_detail(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    conetxt = {
        'trainer':trainer,
    }
    return render(request, 'Trainer/trainer_detail.html', conetxt)

@login_required
@permission_required('academy.edit_trainer', raise_exception=True)
def edit_trainer(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    if request.method == 'POST':
        form = TrainerForm(request.POST, instance=trainer)
        if form.is_valid():
            form.save()
            return redirect('trainers')
    form = TrainerForm(instance=trainer)
    context = {
        'form':form,
        'trainer':trainer,
    }
    return render(request, 'Trainer/edit_trainer.html', context)


@login_required
@permission_required('academy.delete_trainer', raise_exception=True)
def delete_trainer(request, id):
    trainer = get_object_or_404(Trainer, id=id)
    trainer.delete()
    return redirect('trainers')


@login_required
@permission_required('academy.add_trainer', raise_exception=True)
def add_trainer(request):
    if request.method == 'POST':
        form = TrainerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    form = TrainerForm()
    context = {
        'form':form,
    }
    return render(request, 'Trainer/add_trainer.html', context)

#  End Of trainer Crud Operations





# Operations on Students
def student_list(request):
    student = Student.objects.all()
    context = {
        'student':student,
    }
    return render(request, 'Student/student_list.html', context)


#   Crud Operations on Students 
    #   read operation 

def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    context = {
        'student':student,
    }
    return render(request, 'Student/student_detail.html', context)

@login_required
@permission_required('academy.edit_student', raise_exception=True)
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student )
        if form.is_valid():
            form.save()
            return redirect('student_list')
    form = StudentForm(instance=student)
    context = {
        'form':form,
        'student':student,
    }
    return render(request, 'Student/edit_student.html', context)

@login_required
@permission_required('academy.delete_student', raise_exception=True)
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

@login_required
@permission_required('academy.add_student', raise_exception=True)
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    form = StudentForm()
    context = {
        'form':form,
    }
    return render(request, 'Student/add_student.html', context)


#  End of Student's Operations 