import logging
from time import perf_counter

logger = logging.getLogger("config.request")


class RequestLoggingMiddleware:
    """Registra método, caminho, status e duração de cada requisição."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = perf_counter()

        try:
            response = self.get_response(request)
        except Exception:
            duration = (perf_counter() - start_time) * 1000

            logger.exception(
                "Requisição %s %s falhou após %.2f ms",
                request.method,
                request.path,
                duration    
            )
            raise

        duration = (perf_counter() - start_time) * 1000
        status_code = response.status_code

        log_method = (
            logger.info
            if status_code < 400
            else logger.warning
            if status_code < 500
            else logger.error    
        )

        log_method(
            "Requisição %s %s | Status: %s | Duração: %.2f ms",
            request.method,
            request.path,
            status_code,
            duration    
        )

        return response
