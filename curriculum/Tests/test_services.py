# test about sebartion to make tasks between student and teacher by loop to don't mex fields for post
import pytest
from rest_framework.exceptions import PermissionDenied, ValidationError
from curriculum.BusinessLogic.services import TasksServices


@pytest.mark.django_db
def test_tasks_services_logic(teacher_user, student_user):

   task = TasksServices.create_by_teacher(
      user=teacher_user,
      data={"title_task": "Task 1", "title_project": "Proj 1"},
   )

   assert task.task_user == teacher_user
   assert task.title_task == "Task 1"


   with pytest.raises(ValidationError):
      TasksServices.create_by_teacher(
         user=teacher_user,
         data={"title_task": "Task 1", "fix_student": "bad"},
      )


   with pytest.raises(PermissionDenied):
      TasksServices.create_by_teacher(
         user=student_user,
         data={"title_task": "Task 1"}, 
      )


