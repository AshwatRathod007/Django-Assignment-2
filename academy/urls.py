from django.urls import path
from . import views

urlpatterns  = [
    #  Courses CRUD and Template urls 
    path('courses/', views.courses_list, name='course_list'),
    path('courses/course_detail/<int:id>', views.course_detail, name ='course_detail'),
    path('courses/edit_course/<int:id>', views.edit_course, name ='edit_course'),
    path('courses/delete_course/<int:id>', views.delete_course, name='delete_course'),
    path('courses/add_course/', views.add_course, name='add_course'),


    #  Trainers CRUD and template Urls 
    path('trainers/', views.trainers_list, name='trainers'),
    path('trainers/trainer_detail/<int:id>', views.trainer_detail, name = 'trainer_detail'),
    path('trainers/edit_trainer/<int:id>', views.edit_trainer, name = 'edit_trainer'),
    path('trainers/delete_trainer/<int:id>', views.delete_trainer, name = 'delete_trainer'),
    path('trainers/add_trainer/', views.add_trainer, name = 'add_trainer'),




    #  Students CRUD and Template URls 
    path('students/', views.student_list, name='student_list'),
    path('students/student_detail/<int:id>', views.student_detail, name='student_detail'),
    path('students/edit_student/<int:id>', views.edit_student, name='edit_student'),
    path('students/delete_student/<int:id>', views.delete_student, name='delete_student'),
    path('students/add_student/', views.add_student , name='add_student'),
]