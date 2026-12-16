#condition on class Tasks is separtion between Teacher and Student for post
from ..models import *
from rest_framework.exceptions import PermissionDenied, ValidationError
from django.db import transaction

TEACHER_FIELDS = {"title_task", "title_project", "task"}
STUDENT_FIELDS = {"fix_student",  "project"}

class TasksServices:
    #title_task &  task
    @staticmethod
    @transaction.atomic
    def create_by_teacher(user, data: dict):
        teacher = getattr(user, "teachers", None)
     
        if not teacher:
           raise PermissionDenied("you are not teacher")

        if not data or not set(data.keys()).issubset(TEACHER_FIELDS):
            raise ValidationError(
                f"Teacher can only set 'title_task' and 'title_project' , 'task': {sorted(TEACHER_FIELDS)}."
            )

        return Tasks.objects.create(
            task_user=user,
            title_task=data.get("title_task", ""),
            title_project=data.get("title_project", ""),
            task=data.get("task"),
        )

    
    # fix_student & title_project & project
    @staticmethod
    @transaction.atomic
    def submit_by_student(user, data: dict):
        student = getattr(user, "students", None)

        if not student:
           raise PermissionDenied("you are not student")

        if not data or not set(data.keys()).issubset(STUDENT_FIELDS):
            raise ValidationError(
                f"Student only set 'fix_student' ,  'project': {sorted(STUDENT_FIELDS)}"
            )

        return Tasks.objects.create(
            task_user=user,
            fix_student=data.get("fix_student"),
            project=data.get("project"),
        )

    
#condition here on class Notification arrived for Teacher and Student 





