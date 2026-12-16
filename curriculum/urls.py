from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import  StudentViewset, TeacherViewset, SubjectViewset, TasksViewset

r = DefaultRouter()

r.register(r'students', StudentViewset, basename='student')
r.register(r'teachers', TeacherViewset, basename='teacher')
r.register(r'subjects', SubjectViewset, basename='subject')
r.register(r'tasks', TasksViewset, basename='task')

urlpatterns = [
    path('', include(r.urls))
]








