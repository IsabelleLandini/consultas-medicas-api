from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.reverse import reverse
from rest_framework.test import APITestCase

from professionals.models import Professional


class ProfessionalAPITests(APITestCase):
    """Testa autenticação e operações CRUD da API de profissionais."""

    def authenticate_test_user(self):
        """Cria um usuário de teste e autentica as requisições."""
        user = get_user_model().objects.create_user(
            username="usuario_teste",
            password="senha_teste_123",
        )

        self.client.force_authenticate(user=user)

    def test_list_requires_authentication(self):
        """Verifica se a listagem exige autenticação."""
        url = reverse("professional-list")

        response = self.client.get(url)

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED,    
        )

    def test_list_professionals_authenticated(self):
        """Verifica se um usuário autenticado consegue listar profissionais."""
        self.authenticate_test_user()

        Professional.objects.create(
            social_name="Ana Costa",
            profession="Psicóloga",
            address="Rua das Flores, 100",
            contact="12988887777",    
        )

        url = reverse("professional-list")
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["social_name"], "Ana Costa")

    def test_create_professional(self):
        """Verifica se o cadastro cria e persiste um profissional."""
        self.authenticate_test_user()

        url = reverse("professional-list")

        data = {
            "social_name": "Carolina Mendes",
            "profession": "Psicóloga",
            "address": "Rua das Acácias, 150",
            "contact": "12987654321",
        }

        response = self.client.post(url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Professional.objects.count(), 1)
        self.assertEqual(
            Professional.objects.first().social_name,
            "Carolina Mendes",    
        )

    def test_create_professional_without_required_data(self):
        """Verifica se o cadastro sem campos obrigatórios é rejeitado."""
        self.authenticate_test_user()

        url = reverse("professional-list")
        response = self.client.post(url, {}, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Professional.objects.count(), 0)

    def test_create_professional_with_blank_fields(self):
        """Verifica se campos contendo apenas espaços são rejeitados."""
        self.authenticate_test_user()

        url = reverse("professional-list")

        data = {
            "social_name": "   ",
            "profession": "Psicóloga",
            "address": "Rua das Flores, 100",
            "contact": "12988887777",    
        }

        response = self.client.post(url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Professional.objects.count(), 0)

    def test_update_professional(self):
        """Verifica se a atualização parcial altera os dados persistidos."""
        self.authenticate_test_user()

        professional = Professional.objects.create(
            social_name="Ana Costa",
            profession="Psicóloga",
            address="Rua das Flores, 100",
            contact="12988887777",   
        )

        url = reverse("professional-detail", args=[professional.id])

        data = {
            "social_name": "Ana Costa Atualizada",    
        }

        response = self.client.patch(url, data, format="json")

        professional.refresh_from_db()

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(
            professional.social_name,
            "Ana Costa Atualizada",
        )

    def test_retrieve_nonexistent_professional(self):
        """Verifica se a consulta a um profissional inexistente retorna 404."""
        self.authenticate_test_user()

        url=reverse("professional-detail", args=[9999])
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_nonexistent_professional(self):
        """Verifica se a atualização de profissional inexistente retorna 404."""
        self.authenticate_test_user()

        url = reverse("professional-detail", args=[9999])
        data = {"social_name": "Nome atualizado"}

        response = self.client.patch(url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_nonexistent_professional(self):
        """Verifica se a exclusão de profissional inexistente retorna 404."""
        self.authenticate_test_user()

        url = reverse("professional-detail", args=[9999])
        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_professional(self):
        """Verifica se a exclusão remove o profissional do banco."""
        self.authenticate_test_user()

        professional = Professional.objects.create(
            social_name="Ana Costa",
            profession="Psicóloga",
            address="Rua das Flores, 100",
            contact="12988887777",  
        )

        url = reverse("professional-detail", args=[professional.id])

        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Professional.objects.count(), 0)
        