from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from rest_framework.views import APIView
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView)

from .serializers import PatientSerializer
from .models import Patient


class ListPatientsAPIView(ListCreateAPIView):
    """
    API view to list or create patients.
    """
    allowed_methods = ['GET', 'POST']
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()
    
    
class DetailPasientsAPIView(RetrieveUpdateDestroyAPIView):
    """
    API view to retrieve, update, or delete a patient by ID.
    """
    allowed_methods = ['GET', 'PUT', 'DELETE']
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()