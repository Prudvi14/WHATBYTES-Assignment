from django.urls import path, include
from rest_framework import routers
from core.views import PatientViewSet, DoctorViewSet, MappingViewSet, mappings_by_patient
from accounts.views import RegisterView, LoginView, RefreshTokenView

router = routers.DefaultRouter()
router.register(r'patients', PatientViewSet, basename='patient')
router.register(r'doctors', DoctorViewSet, basename='doctor')
router.register(r'mappings', MappingViewSet, basename='mapping')

urlpatterns = [
    # Auth
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('auth/token/refresh/', RefreshTokenView.as_view(), name='token_refresh'),
    # Core resources
    path('', include(router.urls)),
    # Custom mapping endpoint for patient -> doctors
    path('mappings/<int:patient_id>/', mappings_by_patient, name='mappings_by_patient'),
]
