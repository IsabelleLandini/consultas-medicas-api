from rest_framework import serializers

from .models import Professional


class ProfessionalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Professional
        fields = (
            "id",
            "social_name",
            "profession",
            "address",
            "contact",   
        )

    def validate(self, attrs):
        for field in ("social_name", "profession", "address", "contact"):
            value = attrs.get(field)

            if isinstance(value, str):
                value = value.strip()

                if not value:
                    raise serializers.ValidationError(
                        {field: "Este campo não pode conter apenas espaços."}    
                    )

                attrs[field] = value

        return attrs
