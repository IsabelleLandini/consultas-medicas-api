import logging

from rest_framework.viewsets import ModelViewSet

from .models import Professional
from .serializers import ProfessionalSerializer

logger = logging.getLogger(__name__)

class ProfessionalViewSet(ModelViewSet):
    queryset = Professional.objects.all()
    serializer_class = ProfessionalSerializer

    def perform_create(self, serializer):
        professional = serializer.save()
        logger.info(
            "Profissional cadastrado. ID: %s",
            professional.id
        )

    def perform_update(self, serializer):
        professional = serializer.save()
        logger.info(
            "Profissional atualido. ID: %s",
            professional.id
        )

    def perform_destroy(self, instance):
        professional_id = instance.id
        instance.delete()
        logger.info(
            "Profissional excluído. ID: %s",
            professional_id    
        )
