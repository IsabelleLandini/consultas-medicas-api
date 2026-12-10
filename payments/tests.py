from decimal import Decimal

from django.contrib.auth.models import User
from django.test import SimpleTestCase, TestCase
from rest_framework.test import APIClient

from appointments.models import Appointment
from payments.gateways.asaas_mock import AsaasMockGateway
from payments.models import Payment
from payments.services import create_payment
from professionals.models import Professional


class AsaasMockGatewayTests(SimpleTestCase):
    """Testa as regras de cobrança e split do gateway simulado."""
    def setUp(self):
        self.gateway = AsaasMockGateway()
        self.amount = Decimal("200.00")
        self.wallet_id = "wallet_profissional_123"
        self.percentage = Decimal(80)

    def test_create_payment_successfully(self):
        payment = self.gateway.create_payment(
            amount=self.amount,
            professional_wallet_id=self.wallet_id,
            professional_percentage=self.percentage,
        )

        self.assertTrue(payment["id"].startswith("mock_"))
        self.assertEqual(payment["status"], "PENDING")
        self.assertEqual(payment["amount"], Decimal("200.00"))

    def test_calculate_fee_and_split_correctly(self):
        """Verifica o cálculo da tarifa e a divisão dos valores."""
        payment = self.gateway.create_payment(
            amount=self.amount,
            professional_wallet_id=self.wallet_id,
            professional_percentage=self.percentage,
        )

        self.assertEqual(payment["fee"], Decimal("5.98"))
        self.assertEqual(payment["net_amount"], Decimal("194.02"))
        self.assertEqual(
            payment["split"][0]["amount"],
            Decimal("155.22"),
        )
        self.assertEqual(
            payment["split"][1]["amount"],
            Decimal("38.80"),
        )

    def test_split_amounts_sum_to_net_amount(self):
        """Verifica se a soma do split corresponde ao valor líquido."""
        payment = self.gateway.create_payment(
            amount=self.amount,
            professional_wallet_id=self.wallet_id,
            professional_percentage=self.percentage,
        )

        total_split = sum(item["amount"] for item in payment["split"])

        self.assertEqual(total_split, payment["net_amount"])

    def test_create_payment_with_failed_status(self):
        self.gateway = AsaasMockGateway(simulated_status="FAILED")

        payment = self.gateway.create_payment(
            amount=self.amount,
            professional_wallet_id=self.wallet_id,
            professional_percentage=self.percentage,
        )

        self.assertEqual(payment["status"], "FAILED")

    def test_reject_negative_amount(self):
        with self.assertRaisesMessage(
            ValueError,
            "O valor da cobrança deve ser positivo.",
        ):
            self.gateway.create_payment(
                amount=Decimal("-100.00"),
                professional_wallet_id=self.wallet_id,
                professional_percentage=self.percentage,
            )

    def test_reject_invalid_percentage(self):
        """Verifica se percentuais fora do intervalo permitido são rejeitados."""
        with self.assertRaisesMessage(
            ValueError, "O percentual deve estar entre 0 e 100."
        ):
            self.gateway.create_payment(
                amount=self.amount,
                professional_wallet_id=self.wallet_id,
                professional_percentage=Decimal(120),
            )

    def test_reject_invalid_simulated_status(self):
        with self.assertRaisesMessage(
            ValueError,
            "Status de pagamento inválido.",
        ):
            AsaasMockGateway(simulated_status="UNKNOWN")

    def test_reject_empty_wallet_id(self):
        with self.assertRaisesMessage(
            ValueError,
            "A carteira do profissional é obrigatória.",
        ):
            self.gateway.create_payment(
                amount=self.amount,
                professional_wallet_id="",
                professional_percentage=self.percentage,
            )


class PaymentModelTests(TestCase):
    """Testa o comportamento do modelo de pagamentos."""
    def test_payment_string_representation(self):
        professional = Professional.objects.create(
            social_name="Maria Silva",
            profession="Cardiologista",
            address="Rua das Flores, 100",
            contact="maria.silva@example.com",
        )

        appointment = Appointment.objects.create(
            date="2026-12-15T14:00:00Z",
            professional=professional,
        )

        payment = Payment.objects.create(
            appointment=appointment,
            amount=Decimal("200.00"),
            net_amount=Decimal("194.02"),
            professional_amount=Decimal("155.22"),
            platform_amount=Decimal("38.80"),
        )

        self.assertEqual(
            str(payment),
            f"Pagamento {payment.id} - PENDING",
        )


class PaymentServiceTests(TestCase):
    """Testa a criação e persistência de pagamentos."""
    def setUp(self):
        self.professional = Professional.objects.create(
            social_name="Maria Silva",
            profession="Cardiologista",
            address="Rua das Flores, 100",
            contact="maria.silva@example.com",
        )

        self.appointment = Appointment.objects.create(
            date="2026-12-15T14:00:00Z",
            professional=self.professional,
        )

        self.amount = Decimal("200.00")
        self.wallet_id = "wallet_profissional_123"

    def test_create_payment_successfully(self):
        payment = create_payment(
            appointment=self.appointment,
            amount=self.amount,
            professional_wallet_id=self.wallet_id,
        )

        self.assertIsNotNone(payment.id)
        self.assertEqual(payment.status, Payment.Status.PENDING)
        self.assertTrue(payment.gateway_payment_id.startswith("mock_"))

    def test_persist_payment_split_correctly(self):
        """Verifica se os valores da tarifa e do split são persistidos corretamente."""
        payment = create_payment(
            appointment=self.appointment,
            amount=self.amount,
            professional_wallet_id=self.wallet_id,
        )

        self.assertEqual(payment.amount, Decimal("200.00"))
        self.assertEqual(payment.net_amount, Decimal("194.02"))
        self.assertEqual(
            payment.professional_amount,
            Decimal("155.22"),
        )
        self.assertEqual(
            payment.platform_amount,
            Decimal("38.80"),
        )
        self.assertEqual(payment.gateway_fee, Decimal("5.98"))

    def test_reject_invalid_amount(self):
        """Verifica se um valor inválido impede a criação do pagamento."""
        with self.assertRaisesMessage(
            ValueError,
            "O valor da cobrança deve ser positivo.",
        ):
            create_payment(
                appointment=self.appointment,
                amount=Decimal("-100.00"),
                professional_wallet_id=self.wallet_id,
            )

        self.assertEqual(Payment.objects.count(), 0)


class PaymentAPITests(TestCase):
    """Testa os endpoints de pagamento e suas regras de acesso."""
    def setUp(self):
        self.client = APIClient()

        self.user = User.objects.create_user(
            username="testuser",
            password="testpassword123",
        )

        self.client.force_authenticate(user=self.user)

        self.professional = Professional.objects.create(
            social_name="Maria Silva",
            profession="Cardiologista",
            address="Rua das Flores, 100",
            contact="maria.silva@example.com",
        )

        self.appointment = Appointment.objects.create(
            date="2026-12-15T14:00:00Z",
            professional=self.professional,
        )

    def test_create_payment_successfully(self):
        response = self.client.post(
            "/api/payments/",
            {
                "appointment": self.appointment.id,
                "amount": "200.00",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["amount"], "200.00")
        self.assertEqual(response.data["gateway_fee"], "5.98")
        self.assertEqual(response.data["net_amount"], "194.02")
        self.assertEqual(response.data["professional_amount"], "155.22")
        self.assertEqual(response.data["platform_amount"], "38.80")
        self.assertEqual(response.data["status"], "PENDING")
        self.assertTrue(response.data["gateway_payment_id"].startswith("mock_"))
        self.assertEqual(Payment.objects.count(), 1)

    def test_reject_payment_without_authentication(self):
        """Verifica se usuários não autenticados não conseguem criar pagamentos."""
        client = APIClient()

        response = client.post(
            "/api/payments/",
            {
                "appointment": self.appointment.id,
                "amount": "200.00",
            },
            format="json",
        )

        self.assertIn(response.status_code, [401, 403])
        self.assertEqual(Payment.objects.count(), 0)

    def test_reject_invalid_amount(self):
        response = self.client.post(
            "/api/payments/",
            {
                "appointment": self.appointment.id,
                "amount": "valor_invalido",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(Payment.objects.count(), 0)
