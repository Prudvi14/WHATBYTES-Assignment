from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Patient, Doctor, PatientDoctorMapping

class PatientSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.id")
    class Meta:
        model = Patient
        fields = ["id", "name", "age", "gender", "address", "created_by", "created_at", "updated_at"]

    def create(self, validated_data):
        request = self.context.get("request")
        validated_data["created_by"] = request.user
        return super().create(validated_data)

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ["id", "name", "specialty", "email", "phone", "created_at", "updated_at"]

class MappingSerializer(serializers.ModelSerializer):
    assigned_by = serializers.ReadOnlyField(source="assigned_by.id")
    class Meta:
        model = PatientDoctorMapping
        fields = ["id", "patient", "doctor", "assigned_by", "created_at", "updated_at"]

    def validate(self, attrs):
        request = self.context.get("request")
        patient = attrs.get("patient")
        if request and patient and patient.created_by != request.user:
            raise serializers.ValidationError("You can only assign doctors to your own patients.")
        return attrs

    def create(self, validated_data):
        request = self.context.get("request")
        if request and request.user and request.user.is_authenticated:
            validated_data["assigned_by"] = request.user
        return super().create(validated_data)

class DoctorForPatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ["id", "name", "specialty", "email", "phone"]
