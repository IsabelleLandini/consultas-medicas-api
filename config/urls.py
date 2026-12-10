from typing import ClassVar

from django.contrib import admin
from django.urls import include, path
from drf_spectacular.utils import extend_schema
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


class PublicObtainAuthToken(ObtainAuthToken):
    authentication_classes: ClassVar[list] = []
    permission_classes: ClassVar[list] = [AllowAny]

    @extend_schema(auth=[])
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


@api_view(["GET"])
@permission_classes([AllowAny])
def api_root(request):
    return Response(
        {
            "message": "API de Gerenciamento de Consultas Médicas",
            "status": "online",
            "documentation": "/api/docs/",    
        }    
    )


urlpatterns = [
    path("", api_root, name="api_root"),
    path('admin/', admin.site.urls),

    # Rotas da API
    path("api/", include("professionals.urls")),
    path("api/", include("appointments.urls")),
    path("api/", include("payments.urls")),

    # Autenticação
    path("api/token/", PublicObtainAuthToken.as_view(), name="api_token"),

    # Documentação da API
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]
