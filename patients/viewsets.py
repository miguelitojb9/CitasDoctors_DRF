from rest_framework import viewsets
from rest_framework.response import Response

from patients.models import Patient, Insurance, MedicalRecord
from patients.serializers import (
    PatientSerializer,
    InsuranceSerializer,
    MedicalRecordSerializer
)


class PatientViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing patient instances.
    """
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()
    
    
class InsuranceViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing insurance instances.
    """
    serializer_class = InsuranceSerializer
    queryset = Insurance.objects.all()
    
    
class MedicalRecordViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing medical record instances.
    """
    serializer_class = MedicalRecordSerializer
    queryset = MedicalRecord.objects.all()
    