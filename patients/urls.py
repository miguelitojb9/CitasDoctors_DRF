from django.urls import path, include
from . import viewsets
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'patients', viewsets.PatientViewSet)
router.register(r'insurances', viewsets.InsuranceViewSet)
router.register(r'medical-records', viewsets.MedicalRecordViewSet)


urlpatterns = router.urls