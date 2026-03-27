from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from .models import Student
from .serializers import StudentSerializer
from rest_framework.permissions import IsAuthenticated

class StudentGenericAPIView(GenericAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "student_id"
    lookup_url_kwarg = "student_id"
    
    def get(self, request, student_id=None):
        if student_id:
            student = self.get_object()
            serializer = self.get_serializer(student)
            return Response(serializer.data)

        serializer = self.get_serializer(self.get_queryset(), many=True)
        return Response(serializer.data)

    def post(self, request, student_id=None):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        student = serializer.save()
        return Response({"message": "Student created", "student_id": student.student_id}, status=status.HTTP_201_CREATED)  

    def put(self, request, student_id=None):
        student =self.get_object()
        serializer = self.get_serializer(student, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)  
        serializer.save()
        return Response({"message": "Student updated"}, status=status.HTTP_200_OK)

    def delete(self, request, student_id=None):
        student = self.get_object().delete()
        return Response({"message": "Student deleted"}, status=status.HTTP_200_OK)
    