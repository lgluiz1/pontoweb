from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Usuario
from sistema.models import Ponto, Horario, Feriado, Fechamento, BancoDeHoras
from funcionarios.models import Funcionario
from django.contrib.auth import authenticate, login as auth_login, logout


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            auth_login(request, user)
            return redirect("dashboard")

    return render(request, "login.html")


@login_required
def dashboard(request):
    context = {
        "trabalhando": 16,
        "faltantes": 3,
    }
    return render(request, "dashboard.html", context)


def logout_view(request):
    logout(request)
    return redirect("login")