from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Any


class PaymentGateway(ABC):
    @abstractmethod
    def create_payment(
        self,
        amount: Decimal,
        professional_wallet_id: str,
        professional_percentage: Decimal,
    ) -> dict[str, Any]:
        """Cria uma cobrança e configura o split de pagamento."""
        raise NotImplementedError
