from django.shortcuts import render

from rest_framework.generics import (
    RetrieveUpdateDestroyAPIView,
    ListCreateAPIView,
    )

from .models import (
    Doctor,
    Department,
    DoctorAvailability,
    MedicalNote
    )
from .serializers import (
    DoctorSerializer,
    DepartmentSerializer,
    DoctorAvailabilitySerializer,
    MedicalNoteSerializer)
# Create your views here.


class DoctorListCreateAPIView(ListCreateAPIView):
    """
    API view to list or create doctors.
    """
    allowed_methods = ['GET', 'POST']
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()
    
    
class DoctorDetailAPIView(RetrieveUpdateDestroyAPIView):
    """
    API view to retrieve, update, or delete a doctor by ID.
    """
    allowed_methods = ['GET', 'PUT', 'DELETE']
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()