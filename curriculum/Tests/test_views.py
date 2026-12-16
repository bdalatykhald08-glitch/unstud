#test get for student on this class don't post on it [subject, lecture] and test post
#  and get on tasks for both and test auth for stranger
import pytest
from rest_framework import status


@pytest.mark.django_db
def test_tasks(api_client, student_client, teacher_client):
    url = "/tasks/"

    res_annon = api_client.get(url)
    assert res_annon.status_code == status.HTTP_401_UNAUTHORIZED

    
    res_student = student_client.get(url)
    assert res_student.status_code == status.HTTP_200_OK


    res_teacher = teacher_client.get(url)
    assert res_teacher.status_code == status.HTTP_200_OK


