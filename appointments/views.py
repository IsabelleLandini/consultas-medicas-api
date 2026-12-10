import logging

from rest_framework.exceptions import ValidationError
from rest_framework.viewsets import ModelViewSet

from .models import Appointment
from .serializers import AppointmentSerializer

logger = logging.getLogger(__name__)

class AppointmentViewSet(ModelViewSet):
    """Gerencia as operações CRUD das consultas médicas."""
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

    def get_queryset(self):
        """
        Retorna as consultas cadastradas, com filtro opcional por profissional.

        Valida o ID informado antes de aplicar o filtro.
        """
        queryset = super().get_queryset()
        professional_id = self.request.query_params.get("professional_id")

        if professional_id:
            try:
               professional_id = int(professional_id)
            except ValueError:
                raise ValidationError(
                    {"professional_id": "Informe um ID numérico válido."}
                )

            if professional_id < 1:
                raise ValidationError(
                    {"professional_id": "O ID deve ser maior que zero."}    
                )

            queryset = queryset.filter(professional_id=professional_id)

        return queryset

    def perform_create(self, serializer):
        appointment = serializer.save()
        logger.info(
            "Consulta cadastrada. ID: %s | Profissional ID: %s",
            appointment.id,
            appointment.professional_id,    
        )

    def perform_update(self, serializer):
        appointment = serializer.save()
        logger.info(
            "Consulta atualizada. ID: %s | Profissional ID: %s",
            appointment.id,
            appointment.professional_id,    
        )

    def perform_destroy(self, instance):
        appointment_id = instance.id
        professional_id = instance.professional_id
        instance.delete()
        logger.info(
            "Consulta excluída. ID: %s | Profissional ID: %s",
            appointment_id,
            professional_id    
        )
        