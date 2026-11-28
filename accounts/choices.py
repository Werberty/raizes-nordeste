from django.db import models


class FuncoesChoice(models.TextChoices):
    GERENTE = 'gerente', 'Gerente'
    ATENDENTE = 'atendente', 'Atendente'
    COZINHA = 'cozinha', 'Cozinha'
    CLIENTE = 'cliente', 'Cliente'
