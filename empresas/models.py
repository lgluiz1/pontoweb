from django.db import models

class Empresa(models.Model):
    nome = models.CharField(max_length=255, null=True, blank=True)
    cnpj = models.CharField(max_length=18, unique=True)
    estado = models.CharField(max_length=2, null=True, blank=True)
    municipio = models.CharField(max_length=255, null=True, blank=True)
    codigo_ibge = models.CharField(max_length=10, null=True, blank=True)
    ativa = models.BooleanField(default=True)
    logo = models.ImageField(upload_to='logos/', null=True, blank=True)

    usuario_admin = models.OneToOneField(
        'usuarios.Usuario',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='empresa_admin'
    )

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = 'Empresa'
        verbose_name_plural = 'Empresas'