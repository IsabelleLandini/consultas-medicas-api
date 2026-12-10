from typing import ClassVar

from rest_framework import serializers

from payments.models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields: ClassVar[list[str]] = [
            "id",
            "appointment",
            "amount",
            "gateway_fee",
            "net_amount",
            "professional_amount",
            "platform_amount",
            "status",
            "gateway_payment_id",
            "created_at",
            "updated_at",
        ]
        read_only_fields: ClassVar[list[str]] = [
            "id",
            "gateway_fee",
            "net_amount",
            "professional_amount",
            "platform_amount",
            "status",
            "gateway_payment_id",
            "created_at",
            "updated_at",
        ]
