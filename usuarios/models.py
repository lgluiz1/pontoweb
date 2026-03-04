from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):

    empresa = models.ForeignKey(
        'empresas.Empresa',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='usuarios'
    )

    telefone = models.CharField(max_length=20, null=True, blank=True)
    cargo = models.CharField(max_length=255, null=True, blank=True)
    departamento = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        verbose_name = "Usuário"
        verbose_name_plural = "Usuários"

    def __str__(self):
        return self.username