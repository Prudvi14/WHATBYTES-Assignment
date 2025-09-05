from rest_framework import viewsets, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Patient, Doctor, PatientDoctorMapping
from .serializers import PatientSerializer, DoctorSerializer, MappingSerializer, DoctorForPatientSerializer
from .permissions import IsOwnerForPatient

class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Only the authenticated user's patients
        return Patient.objects.filter(created_by=self.request.user)

    def get_permissions(self):
        if self.action in ["retrieve", "update", "partial_update", "destroy"]:
            return [permissions.IsAuthenticated(), IsOwnerForPatient()]
        return super().get_permissions()

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all().order_by("-created_at")
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class MappingViewSet(viewsets.ModelViewSet):
    queryset = PatientDoctorMapping.objects.select_related("patient","doctor").all().order_by("-created_at")
    serializer_class = MappingSerializer
    permission_classes = [permissions.IsAuthenticated]

@api_view(["GET"])
@permission_classes([permissions.AllowAny])
def mappings_by_patient(request, patient_id: int):
    patient = get_object_or_404(Patient, id=patient_id)
    # For privacy, only owner can see assigned doctors
    if (not request.user.is_authenticated) or (patient.created_by_id != request.user.id):
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
    mappings = PatientDoctorMapping.objects.filter(patient=patient).select_related("doctor")
    doctors = [m.doctor for m in mappings]
    data = DoctorForPatientSerializer(doctors, many=True).data
    return Response(data)
