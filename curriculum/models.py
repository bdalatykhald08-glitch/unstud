from django.db import models
from django.contrib.auth.models import User
from curriculum.BasicModels.Models import TimeUpdate
from .validators import MaxFileSizeValidator


# Create your models here.

class Student(TimeUpdate):

    DEGREE = [('Doctor', 'دكتوراة'), ('Master', 'ماجستير'),
              ('Bacaloria', 'بكلاريوس'), ('Deploma', 'دبلومة')]

    student = models.OneToOneField(User, on_delete=models.CASCADE, related_name='students')
    name_student = models.CharField(max_length=100, db_index=True)
    specialist = models.CharField(max_length=100, unique=True) #filter
    degree = models.CharField(max_length=100, choices=DEGREE) #filter
    semester = models.IntegerField(db_index=True) #filter
    number_uv = models.IntegerField(unique=True)

    def __str__(self):
        return self.name_student

    class Meta:
        ordering = ['-created_at']

        indexes = [
            models.Index(fields=["name_student", "semester"])
        ]


class Teacher(TimeUpdate):
    
    teacher = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teachers')
    name_teacher = models.CharField(max_length=100,  db_index=True) #filter
    main_college = models.CharField(max_length=100, db_index=True) #filter 
    subject_education = models.CharField(max_length=250) 

    def __str__(self):
        return self.name_teacher

    class Meta:
        ordering = ['-created_at']

        
        indexes = [
            models.Index(fields=["name_teacher", "main_college"])
        ]


class Subject(TimeUpdate):

    subject = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='subjects')
    name_subject = models.CharField(max_length=100, db_index=True) #filter
    number_semester = models.IntegerField(db_index=True) #filter

    def __str__(self):
        return self.name_subject

    class Meta:
        ordering = ['-created_at']

        
        indexes = [
            models.Index(fields=["name_subject", "number_semester"])
        ]


class Item(TimeUpdate):

    student_item = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='student_items')
    subject_item = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='student_items')
    
    class Meta:
        constraints = [models.UniqueConstraint(fields=["student_item", "subject_item"],
                                               name="unique_student_subject_item")]


lecture_file_limit = MaxFileSizeValidator(30)
record_limit = MaxFileSizeValidator(50)
task_file_limit = MaxFileSizeValidator(15)
submission_limit = MaxFileSizeValidator(25)


def lecture_file_upload_to(instance, filename):
    return f"lectures/subject_{instance.lecture_id}/lec_{instance.number_lecture}/{filename}"
    
class Lectures(TimeUpdate):

    lecture = models.ForeignKey(Subject,  on_delete=models.CASCADE, related_name='lectures')
    title_lecture = models.CharField(max_length=60, db_index=True) #filter
    number_lecture = models.PositiveIntegerField(db_index=True)
    file = models.FileField(upload_to=lecture_file_upload_to, validators=[lecture_file_limit])
    record = models.FileField(upload_to=lecture_file_upload_to, null=True, blank=True, validators=[record_limit])
    video_url = models.URLField(max_length=500, null=True, blank=True)

    def __str__(self):
        return self.title_lecture

    class Meta:
        ordering = ['-created_at']

        
        indexes = [
            models.Index(fields=["title_lecture", "number_lecture"])
        ]


def tasks_upload_to(instance, filename):
    return f"tasks/task_{instance.id}/{filename}"

class Tasks(TimeUpdate):

    task_user = models.ForeignKey(User,  on_delete=models.CASCADE, related_name='task_users', null=True, blank=True)
    title_task = models.CharField(max_length=60) #filter
    task = models.FileField(upload_to=tasks_upload_to, validators=[task_file_limit])
    fix_student = models.FileField(upload_to=tasks_upload_to, validators=[submission_limit])
    title_project = models.CharField(max_length=60) #filter
    project = models.FileField(upload_to=tasks_upload_to, validators=[submission_limit])
   

    def __str__(self):
        return f"{self.title_task}"

    class Meta:

        indexes = [
            models.Index(fields=["title_task", "title_project"])
        ]







