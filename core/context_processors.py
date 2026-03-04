def dados_usuario(request):
    if request.user.is_authenticated:

        empresa = getattr(request.user, "empresa_admin", None)

        return {
            "usuario_logado": request.user,
            "empresa_usuario": empresa,
        }

    return {}