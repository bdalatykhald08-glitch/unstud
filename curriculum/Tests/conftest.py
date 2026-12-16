import pytest
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from curriculum.factory import *

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def teacher_user(db):
    teacher = TeacherFactory()
    return getattr(teacher, "teacher", teacher)

@pytest.fixture
def student_user(db):
    student = StudentFactory()
    return getattr(student, "student", student)

@pytest.fixture
def subject(db):
    return SubjectFactory()


@pytest.fixture
def student_client(student_user):
    client = APIClient()
    client.force_authenticate(user=student_user)
    return client


@pytest.fixture
def teacher_client(teacher_user):
    client = APIClient()
    client.force_authenticate(user=teacher_user)
    return client


