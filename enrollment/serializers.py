from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["student_id", "name", "course", "year_level", "year_enrolled"]
        read_only_fields = ["student_id"]
