from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from core.models import Patient, Doctor, PatientDoctorMapping

class HealthcareAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="user@example.com", email="user@example.com", password="pass1234", first_name="User")
        # Login
        res = self.client.post(reverse("login"), {"email": "user@example.com", "password": "pass1234"}, format="json")
        self.access = res.data["access"]
        self.auth = {"HTTP_AUTHORIZATION": f"Bearer {self.access}"}

    def test_register_and_login(self):
        res = self.client.post(reverse("register"), {"name": "Alice", "email": "alice@example.com", "password": "pass1234"}, format="json")
        self.assertEqual(res.status_code, 201)
        res2 = self.client.post(reverse("login"), {"email": "alice@example.com", "password": "pass1234"}, format="json")
        self.assertIn("access", res2.data)

    def test_patient_crud(self):
        # Create
        res = self.client.post("/api/patients/", {"name":"John","age":30,"gender":"M","address":"Addr"}, format="json", **self.auth)
        self.assertEqual(res.status_code, 201)
        pid = res.data["id"]
        # List (only mine)
        res = self.client.get("/api/patients/", **self.auth)
        self.assertEqual(len(res.data), 1)
        # Retrieve
        res = self.client.get(f"/api/patients/{pid}/", **self.auth)
        self.assertEqual(res.status_code, 200)
        # Update
        res = self.client.put(f"/api/patients/{pid}/", {"name":"John Updated","age":31,"gender":"M","address":"New"}, format="json", **self.auth)
        self.assertEqual(res.status_code, 200)
        # Delete
        res = self.client.delete(f"/api/patients/{pid}/", **self.auth)
        self.assertEqual(res.status_code, 204)

    def test_doctor_crud(self):
        # Create (auth required)
        res = self.client.post("/api/doctors/", {"name":"House","specialty":"Diagnostics","email":"house@md.com","phone":"999"}, format="json", **self.auth)
        self.assertEqual(res.status_code, 201)
        did = res.data["id"]
        # List (public)
        res = self.client.get("/api/doctors/")
        self.assertEqual(res.status_code, 200)
        self.assertTrue(len(res.data) >= 1)
        # Retrieve
        res = self.client.get(f"/api/doctors/{did}/")
        self.assertEqual(res.status_code, 200)

    def test_mapping_flow(self):
        # Create patient
        p = self.client.post("/api/patients/", {"name":"Jane","age":25,"gender":"F","address":"Addr"}, format="json", **self.auth).data
        # Create doctor
        d = self.client.post("/api/doctors/", {"name":"Watson","specialty":"GP","email":"watson@gp.com","phone":"111"}, format="json", **self.auth).data
        # Map
        res = self.client.post("/api/mappings/", {"patient": p["id"], "doctor": d["id"]}, format="json", **self.auth)
        self.assertEqual(res.status_code, 201)
        mid = res.data["id"]
        # List all
        res = self.client.get("/api/mappings/", **self.auth)
        self.assertTrue(len(res.data) >= 1)
        # Get doctors by patient
        res = self.client.get(f"/api/mappings/{p['id']}/", **self.auth)
        self.assertEqual(res.status_code, 200)
        self.assertTrue(any(doc["id"] == d["id"] for doc in res.data))
        # Delete mapping
        res = self.client.delete(f"/api/mappings/{mid}/", **self.auth)
        self.assertEqual(res.status_code, 204)
