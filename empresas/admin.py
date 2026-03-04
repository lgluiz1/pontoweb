from django.contrib import admin
from .models import Empresa

@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cnpj', 'estado', 'municipio', 'codigo_ibge', 'ativa')
    search_fields = ('nome', 'cnpj', 'estado', 'municipio')
    list_filter = ('estado', 'ativa')