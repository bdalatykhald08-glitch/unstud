from rest_framework import serializers
from .models import *


class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student

        fields = '__all__'
        read_only_fields = ['student', 'created_at ', 'updated_at']


class TeacherSerializer(serializers.ModelSerializer):

    class Meta:
        model = Teacher

        fields = '__all__'
        read_only_fields = ['teacher', 'created_at ', 'updated_at']


class LectureSerializer(serializers.ModelSerializer): #nested

    class Meta:
        model = Lectures

        fields = '__all__'
        read_only_fields = ['created_at ', 'updated_at']


class SubjectSerializer(serializers.ModelSerializer):

    subject_lecture = LectureSerializer(source='lectures', many=True, read_only=True)

    class Meta:
        model = Subject

        fields = '__all__'
        read_only_fields = ['created_at ', 'updated_at']



class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tasks

        fields = '__all__'
        read_only_fields = ['created_at ', 'updated_at']
















