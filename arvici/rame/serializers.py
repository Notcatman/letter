from rest_framework import serializers
from .models import *

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'email']

class ProfessorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Professor
        fields = ['id', 'name', 'email']

class SkillSerializer(serializers.ModelSerializer):

    class Meta:
        model = Skill
        fields = ['id', 'name']

class RecommendationRequestSerializer(serializers.ModelSerializer):
    # student = StudentSerializer()
    # professor = ProfessorSerializer()

    class Meta:
        model = RecommendationRequest
        fields = ['id', 'student', 'professor', 'message', 'status', 'created_at']

class RecommendationLetterSerializer(serializers.ModelSerializer):
    # skills = SkillSerializer()
    # request = RecommendationRequestSerializer()

    class Meta:
        model = RecommendationLetter
        fields = ['id', 'request', 'skills', 'content', 'created_at']