from rest_framework import viewsets
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from .models import Student, MovieModel
from .serializers import StudentSerializer, MovieSerializer


class MovieViewSet(viewsets.ModelViewSet):
    # authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]
    queryset = MovieModel.objects.all()
    serializer_class = MovieSerializer


class StudentViewSet(viewsets.ModelViewSet):
    # authentication_classes = [BasicAuthentication]
    permission_classes = [IsAdminUser]
    queryset = Student.objects.all()
    serializer_class = StudentSerializer