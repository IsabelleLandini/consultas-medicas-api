from rest_framework.exceptions import ValidationError
from rest_framework.viewsets import ModelViewSet

from .models import Appointment
from .serializers import AppointmentSerializer


class AppointmentViewSet(ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

    def get_queryset(self):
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
    