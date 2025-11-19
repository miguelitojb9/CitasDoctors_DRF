from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from .viewsets import(
    DoctorViewSet,
    DepartmentViewSet,
    DoctorAvailabilityViewSet,
    MedicalNoteViewSet
)

router = DefaultRouter()
router.register(r'doctor', DoctorViewSet, basename='doctor')
router.register(r'department', DepartmentViewSet, basename='department')
router.register(
    r'doctor-availability',
    DoctorAvailabilityViewSet,
    basename='doctor-availability'
)
router.register(r'medical-note', MedicalNoteViewSet, basename='medical-note')

urlpatterns = router.urls