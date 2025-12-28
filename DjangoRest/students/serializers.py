from rest_framework import serializers
from .models import students

class studentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = students
        # field = ('id', 'student_name', 'students_rollno','student_spi')
        fields = '__all__'