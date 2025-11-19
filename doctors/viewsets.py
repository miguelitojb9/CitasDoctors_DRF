from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from doctors.models import Doctor, Department, DoctorAvailability, MedicalNote
from doctors.permissions import IsDoctor
from doctors.serializers import (
    DoctorSerializer,
    DepartmentSerializer,
    DoctorAvailabilitySerializer,
    MedicalNoteSerializer
)
from bookings.serializers import AppointmentSerializer
from bookings.models import Appointment


class DoctorViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing doctor instances.
    """
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    @action(detail=True, methods=['post'], url_path='set-toggle-vacation')
    def toggle_vacation(self, request, pk=None):
        """
        Custom action to toggle a doctor's vacation status.
        """
        doctor = self.get_object()
        doctor.is_on_vacation = not doctor.is_on_vacation
        doctor.save()
        return Response(
            {
                'status': 'vacation status toggled',
                'on_vacation': doctor.is_on_vacation
            }
        )
    
    @action(
            ["GET", "POST", "DELETE"],
            url_path="appointments(?:/(?P<appointment_id>[^/.]+))?",
            detail=True,
            serializer_class=AppointmentSerializer,
        )
    def appointments(self, request, pk, appointment_id=None):
        doctor = self.get_object()
        data = request.data.copy()
        data["doctor"] = doctor.id

        if request.method == "POST":
            serializer = self.serializer_class(data=data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        if request.method == "GET":
            appointments = Appointment.objects.filter(doctor=doctor.id)
            serializer = self.serializer_class(appointments, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        if request.method == "DELETE" and appointment_id:
            try:
                appointment = Appointment.objects.get(id=appointment_id)
                serializer = self.serializer_class(appointment)
                appointment.delete()
                return Response(status=status.HTTP_200_OK)

            except Appointment.DoesNotExist:
                return Response(status=status.HTTP_404_NOT_FOUND)
    
    
class DepartmentViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing department instances.
    """
    serializer_class = DepartmentSerializer
    queryset = Department.objects.all() 

    
class DoctorAvailabilityViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing doctor availability instances.
    """
    serializer_class = DoctorAvailabilitySerializer
    queryset = DoctorAvailability.objects.all()
    
    
class MedicalNoteViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing medical note instances.
    """
    serializer_class = MedicalNoteSerializer
    queryset = MedicalNote.objects.all()
    
