from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from rest_framework import status
from django.utils import timezone


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    request = context['request']

    if response is not None:
        if isinstance(exc, ValidationError):
            mensagem = 'Dados inválidos'
            details = response.data
        elif isinstance(response.data, dict) and 'detail' in response.data:
            mensagem = str(response.data['detail'])
            details = None
        else:
            mensagem = str(exc)
            details = response.data
            
        dado_customizado = {
            'erro': exc.__class__.__name__,
            'message': mensagem,
            'details': details,
            'timestamp': timezone.now().strftime('%Y-%m-%dT%H:%M:%SZ'),
            'path': request.path
        }
        response.data = dado_customizado

    else:
        dado_customizado = {
            'erro': exc.__class__.__name__,
            'message': 'Ocorreu um erro interno no servidor',
            'details': str(exc),
            'timestamp': timezone.now().strftime('%Y-%m-%dT%H:%M:%SZ'),
            'path': request.path
        }
        response = Response(dado_customizado, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return response
