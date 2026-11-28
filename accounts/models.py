from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

from accounts.choices import FuncoesChoice


class User(AbstractUser):
    phone = PhoneNumberField(region="BR", null=True, blank=True)
    full_name = models.CharField(max_length=150)
    role = models.CharField(
        verbose_name=_('Função'), max_length=50, choices=FuncoesChoice.choices
    )

    USERNAME_FIELD = "username"
