from decimal import Decimal
from typing import ClassVar

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from payments.models import Payment
from payments.serializers import PaymentSerializer
from payments.services import create_payment


class PaymentCreateView(generics.CreateAPIView):
    """Gerencia a criação de pagamentos para consultas médicas."""
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes: ClassVar[list] = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        """Valida os dados e cria um pagamento para a consulta informada."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        appointment = serializer.validated_data["appointment"]
        amount = serializer.validated_data["amount"]

        payment = create_payment(
            appointment=appointment,
            amount=Decimal(amount),
            professional_wallet_id="wallet_profissional_123",
        )

        response_serializer = self.get_serializer(payment)

        return Response(response_serializer.data, status=status.HTTP_201_CREATED)
