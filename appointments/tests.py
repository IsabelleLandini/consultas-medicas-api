from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.reverse import reverse
from rest_framework.test import APITestCase

from appointments.models import Appointment
from professionals.models import Professional


class AppointmentAPITests(APITestCase):
    """Testa autenticação e operações CRUD da API de consultas."""

    def authenticate_test_user(self):
        """Cria um usuário de teste e autentica as requisições."""
        user = get_user_model().objects.create_user(
            username="usuario_teste",
            password="senha_teste_123",
        )

        self.client.force_authenticate(user=user)

    def create_test_professional(self):
        """Cria um profissional para ser associado às consultas."""
        return Professional.objects.create(
            social_name="Ana Costa",
            profession="Psicóloga",
            address="Rua das Flores, 100",
            contact="12988887777",
        )

    def create_test_appointment(self, professional):
        """Cria uma consulta de teste vinculada a um profissional."""
        return Appointment.objects.create(
            date="2026-12-10T10:00:00Z",
            professional=professional,
        )

    def test_list_requires_authentication(self):
        """Verifica se a listagem exige autenticação."""
        url = reverse("appointment-list")

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_list_appointments_authenticated(self):
        """Verifica se um usuário autenticado consegue listar consultas."""
        self.authenticate_test_user()
        professional = self.create_test_professional()
        self.create_test_appointment(professional)

        url = reverse("appointment-list")
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_appointment(self):
        """Verifica se uma consulta é criada com profissional válido."""
        self.authenticate_test_user()
        professional = self.create_test_professional()

        url = reverse("appointment-list")
        data = {
            "date": "2026-12-10T10:00:00Z",
            "professional": professional.id  
        }

        response = self.client.post(url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Appointment.objects.count(), 1)
        self.assertEqual(
            Appointment.objects.first().professional_id,
            professional.id,
        )

    def test_create_appointment_without_required_data(self):
        """Verifica se o cadastro sem campos obrigatórios é rejeitado."""
        self.authenticate_test_user()

        url = reverse("appointment-list")
        response = self.client.post(url, {}, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Appointment.objects.count(), 0)

    def test_create_appointment_with_invalid_professional(self):
        """Verifica se uma consulta rejeita profissional inexistente."""
        self.authenticate_test_user()

        url = reverse("appointment-list")
        data = {
            "date": "2026-12-10T10:00:00Z",
            "professional": 999,
        }

        response = self.client.post(url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Appointment.objects.count(), 0)

    def test_filer_appointments_by_professional(self):
        """Verifica se o filtro retorna consultas do profissional informado."""
        self.authenticate_test_user()
        professional = self.create_test_professional()
        another_professional = Professional.objects.create(
            social_name="Carlos Lima",
            profession="Médico",
            address="Av. Central, 200",
            contact="12999998888",    
        )

        self.create_test_appointment(professional)
        self.create_test_appointment(another_professional)

        url = reverse("appointment-list")
        response = self.client.get(
            url,
            {"professional_id": professional.id},    
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(
            response.data[0]["professional"],
            professional.id,    
        )

    def test_filter_appointments_with_non_numeric_professional_id(self):
        """Verifica se o filtro rejeita um ID não numérico."""
        self.authenticate_test_user()

        url = reverse("appointment-list")
        response = self.client.get(
            url,
            {"professional_id": "abc"},    
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_filter_appointments_with_non_positive_professional_id(self):
        """Verifica se o filtro rejeita um ID menor que um."""
        self.authenticate_test_user()

        url = reverse("appointment-list")
        response = self.client.get(
            url,
            {"professional_id": "-1"},    
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_filter_appointments_without_results(self):
       """Verifica se um filtro válido sem resultados retorna lista vazia."""
       self.authenticate_test_user()

       url = reverse("appointment-list")
       response = self.client.get(
            url,
            {"professional_id": 9999},   
        )

       self.assertEqual(response.status_code, status.HTTP_200_OK)
       self.assertEqual(response.data, [])

    def test_update_appointment(self):
        """Verifica se a atualização parcial altera a consulta persistida."""
        self.authenticate_test_user()
        professional = self.create_test_professional()
        appointment = self.create_test_appointment(professional)

        url = reverse("appointment-detail", args=[appointment.id])
        data = {"date": "2026-12-11T14:00:00Z"}

        response = self.client.patch(url, data, format="json")

        appointment.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            appointment.date.isoformat(),
            "2026-12-11T14:00:00+00:00",    
        )

    def test_delete_appointment(self):
        """Verifica se a exclusão remove a consulta do banco."""
        self.authenticate_test_user()
        professional = self.create_test_professional()
        appointment = self.create_test_appointment(professional)

        url = reverse("appointment-detail", args=[appointment.id])
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Appointment.objects.count(), 0)  
        