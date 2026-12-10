from decimal import Decimal

from payments.gateways.asaas_mock import AsaasMockGateway
from payments.models import Payment


def create_payment(
    appointment,
    amount: Decimal,
    professional_wallet_id: str,
    professional_percentage: Decimal = Decimal(80),
) -> Payment:
    """
    Cria um pagamento, processa o split pelo gateway e persiste os valores.
    """

    gateway = AsaasMockGateway()

    gateway_response = gateway.create_payment(
        amount=amount,
        professional_wallet_id=professional_wallet_id,
        professional_percentage=professional_percentage,
    )

    professional_split = gateway_response["split"][0]
    platform_split = gateway_response["split"][1]

    payment = Payment.objects.create(
        appointment=appointment,
        amount=gateway_response["amount"],
        gateway_fee=gateway_response["fee"],
        net_amount=gateway_response["net_amount"],
        professional_amount=professional_split["amount"],
        platform_amount=platform_split["amount"],
        status=gateway_response["status"],
        gateway_payment_id=gateway_response["id"],
    )

    return payment
