import factory
from factory.django import DjangoModelFactory
from .models import *
from django.contrib.auth.models import User

class UserFactory(DjangoModelFactory):

    class Meta:
        model = User

    username = factory.Faker('user_name')
    email = factory.Faker('email')
    password = factory.PostGenerationMethodCall('set_password', '*****')


class StudentFactory(DjangoModelFactory):

    class Meta:
        model = Student

    student = factory.SubFactory(UserFactory)
    name_student = factory.Faker('sentence')
    specialist = factory.Sequence(lambda n: f"{n}")
    degree = factory.Faker('random_element', elements=['Doctor', 'Master', 'Bacaloria', 'Deploma'])
    semester = factory.Faker('random_int')
    number_uv = factory.Sequence(lambda n: f"{n}")

   
class TeacherFactory(DjangoModelFactory):

    class Meta:
        model = Teacher

    teacher = factory.SubFactory(UserFactory)
    name_teacher = factory.Faker('sentence')
    main_college = factory.Faker('sentence')
    subject_education = factory.Faker('sentence')


class SubjectFactory(DjangoModelFactory):

    class Meta:
        model = Subject

    subject = factory.SubFactory(TeacherFactory)
    name_subject = factory.Faker('words')
    number_semester = factory.Faker('random_int')


class LecturesFactory(DjangoModelFactory):

    class Meta:
        model = Lectures

    lecture = factory.SubFactory(SubjectFactory)
    title_lecture = factory.Faker('sentence')
    number_lecture = factory.Faker('random_int')
    file = factory.django.FileField(filename='file.pdf')
    record = factory.django.FileField(filename='test.aud')
    video_url = factory.Faker('url')


class TasksFactory(DjangoModelFactory):

    class Meta:
        model = Tasks

    task_user = factory.SubFactory(UserFactory)
    title_task = factory.Faker('sentence')
    task = factory.django.FileField(filename='task.pdf')
    fix_student = factory.django.FileField(filename='fix_student.pdf')
    title_project = factory.Faker('sentence')
    project = factory.django.FileField(filename='project.pdf')




