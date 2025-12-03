from django.db import models

# Create your models here.
class Course(models.Model):
    Course_name = models.CharField(max_length=100)
    Description = models.TextField()
    Duration = models.PositiveIntegerField(default=1)
    Course_image = models.ImageField(upload_to='course_images/', default='django_image.png')
    

    def __str__(self):
        return self.Course_name


class Trainer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    expertise = models.ForeignKey(Course, on_delete=models.SET_NULL, blank=True, null=True)
    trainer_photo = models.ImageField(upload_to='trainer_images/', default='django_image.png')


    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=50)
    Email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    Enrolled_course = models.ForeignKey(Course, on_delete=models.SET_NULL, blank=True, null=True)
    trainer = models.ForeignKey(Trainer, on_delete=models.SET_NULL, blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def full_name(self):
        return f"{self.first_name} {self.last_name}"