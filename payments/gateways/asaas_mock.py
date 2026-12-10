from decimal import ROUND_HALF_UP, Decimal
from typing import Any, ClassVar
from uuid import uuid4

from .base import PaymentGateway


class AsaasMockGateway(PaymentGateway):
    """Implementa um gateway fictício para simular cobranças e split de pagamentos."""
    # Taxa fictícia para simular o gateway
    FEE_PERCENTAGE = Decimal("2.99")

    VALID_STATUSES: ClassVar[set[str]] = {
        "PENDING",
        "CONFIRMED",
        "RECEIVED",
        "FAILED",
    }

    def __init__(self, simulated_status: str = "PENDING"):
        """Inicializa o gateway com um status de pagamento simulado."""
        if simulated_status not in self.VALID_STATUSES:
            raise ValueError("Status de pagamento inválido.")

        self.simulated_status = simulated_status

    def create_payment(
        self,
        amount: Decimal,
        professional_wallet_id: str,
        professional_percentage: Decimal,
    ) -> dict[str, Any]:
        """
        Simula a criação de uma cobrança e calcula a distribuição do valor.

        Args:
            amount: Valor bruto da cobrança.
            professional_wallet_id: Identificador da carteira do profissional.
            professional_percentage: Percentual destinado ao profissional.

        Returns:
            Dados simulados do pagamento, incluindo tarifa, valor líquido e split.

        Raises:
            ValueError: Quando os dados informados são inválidos.
        """
        if amount <= 0:
            raise ValueError("O valor da cobrança deve ser positivo.")

        if not professional_wallet_id:
            raise ValueError("A carteira do profissional é obrigatória.")

        if not Decimal(0) <= professional_percentage <= Decimal(100):
            raise ValueError("O percentual deve estar entre 0 e 100.")

        # Simula o desconto da tarifa do gateway
        fee = (amount * self.FEE_PERCENTAGE / Decimal(100)).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )

        net_amount = amount - fee

        # Calcula o split sobre o valor líquido
        professional_amount = (
            net_amount * professional_percentage / Decimal(100)
        ).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

        platform_amount = net_amount - professional_amount

        return {
            "id": f"mock_{uuid4().hex}",
            "status": self.simulated_status,
            "amount": amount,
            "fee": fee,
            "net_amount": net_amount,
            "split": [
                {
                    "wallet_id": professional_wallet_id,
                    "percentage": professional_percentage,
                    "amount": professional_amount,
                },
                {
                    "wallet_id": None,
                    "percentage": Decimal(100) - professional_percentage,
                    "amount": platform_amount,
                },
            ],
        }
