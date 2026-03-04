from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Usuario
import secrets
import string

@receiver(post_save, sender=Usuario)
def criar_senha_automatica(sender, instance, created, **kwargs):
    if created:
        senha = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(8))
        instance.user.set_password(senha)
        instance.user.save()

        # Aqui depois você pode chamar task do Celery
        # enviar_email_senha.delay(instance.user.email, senha)