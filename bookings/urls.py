from django.urls import path, include
from .viewsets import AppointmentViewSet, MedicalNoteViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'appointments', AppointmentViewSet, basename='appointment')
router.register(r'medical-notes', MedicalNoteViewSet, basename='medicalnote')

urlpatterns = router.urls
