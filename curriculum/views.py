from django.shortcuts import render
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .serializer import *
from .models import *

# Create your views here.

class StudentViewset(viewsets.ModelViewSet):

    queryset = Student.objects.select_related('student')
    serializer_class = StudentSerializer
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter, 
        filters.OrderingFilter,
    ]

    filterset_fields = ["degree", "semester", "specialist", "number_uv"]
    search_fields = ["name_student"]
    ordering_fields = ["created_at"]
    
    
class TeacherViewset(viewsets.ModelViewSet):

    queryset = Teacher.objects.select_related('teacher')
    serializer_class = TeacherSerializer
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter, 
        filters.OrderingFilter,
    ]

    search_fields = ["name_teacher", "main_college"]
    ordering_fields = ["created_at"]

    
class SubjectViewset(viewsets.ModelViewSet):

    queryset = Subject.objects.select_related('subject').prefetch_related('lectures')
    serializer_class = SubjectSerializer

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter, 
        filters.OrderingFilter,
    ]

    filterset_fields = ["number_semester"]
    search_fields = ["name_subject"]
    ordering_fields = ["created_at"]


class ItemViewset(viewsets.ModelViewSet):

    queryset = Item.objects.select_related('student_item', 'subject_item')

    
class LecturesViewset(viewsets.ModelViewSet):

    queryset = Lectures.objects.select_related('lecture')
    serializer_class = LectureSerializer

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter, 
        filters.OrderingFilter,
    ]

    filterset_fields = ["number_lecture"]
    search_fields = ["title_lecture"]
    ordering_fields = ["created_at"]

    
class TasksViewset(viewsets.ModelViewSet):

    queryset = Tasks.objects.select_related('task_user')
    serializer_class = TaskSerializer
    
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter, 
        filters.OrderingFilter,
    ]

    search_fields = ["title_task", "title_project"]
    ordering_fields = ["created_at"]



