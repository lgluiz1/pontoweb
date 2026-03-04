from django.db import models

PAGAMENTOS = (
    ('normal', 'Normal'),
    ('extra', 'Extra'),
    ('noturno', 'Noturno'),
    ('compensacao', 'Compensação'),
)
TIPO_PAGAMENTO = (
    ('credito', 'Credito'),
    ('debito', 'Debito'),
    ('transferencia', 'Transferencia'),
    ('Dinheiro', 'Dinheiro'),
)
FERIADOS = (
    ('nacional', 'Nacional'),
    ('estadual', 'Estadual'),
    ('municipal', 'Municipal'),
    ('empresarial', 'Empresarial'),
)
TIPO_PONTO = (
    ('entrada', 'Entrada'),
    ('intervalo', 'Intervalo'),
    ('retorno', 'Retorno'),
    ('saida', 'Saída'),
)
DIA_SEMANA = (
    ('segunda', 'Segunda-feira'),
    ('terca', 'Terca-feira'),
    ('quarta', 'Quarta-feira'),
    ('quinta', 'Quinta-feira'),
    ('sexta', 'Sexta-feira'),
    ('sabado', 'Sábado'),
    ('domingo', 'Domingo'),
)
class ArquivosImportados(models.Model):
    empresa = models.ForeignKey('empresas.Empresa', on_delete=models.CASCADE)
    nome_arquivo = models.CharField(max_length=255)
    data_importacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome_arquivo
    
    class Meta:
        verbose_name = 'Arquivo Importado'
        verbose_name_plural = 'Arquivos Importados'

class PontoReal(models.Model):
    funcionario = models.ForeignKey('funcionarios.Funcionario', on_delete=models.CASCADE)
    data_hora = models.DateTimeField()
    tipo = models.CharField(max_length=20)  # entrada, saída, etc
    recebido_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.funcionario} - {self.data_hora}"

    class Meta:
        verbose_name = 'Ponto Real'
        verbose_name_plural = 'Pontos Reais'

class Horario(models.Model):
    empresa = models.ForeignKey('empresas.Empresa', on_delete=models.CASCADE)
    nome = models.CharField(max_length=255)
    hora_entrada = models.TimeField()
    hora_saida = models.TimeField()
    intervalo_inicio = models.TimeField()
    intervalo_fim = models.TimeField()
    carga_horaria_diaria = models.DecimalField(max_digits=5, decimal_places=2)
    trabalha_sabado = models.BooleanField(default=False)
    trabalha_domingo = models.BooleanField(default=False)
    domingo_100 = models.BooleanField(default=False)
    sabado_50 = models.BooleanField(default=False)
    adicional_noturno_percentual = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    inicio_noturno = models.TimeField()
    fim_noturno = models.TimeField()

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = 'Horário'
        verbose_name_plural = 'Horários'


class Ponto(models.Model):
    empresa = models.ForeignKey('empresas.Empresa', on_delete=models.CASCADE)
    funcionario = models.ForeignKey('funcionarios.Funcionario', on_delete=models.CASCADE)
    data_hora = models.DateTimeField()
    origem_arquivo = models.ForeignKey('ArquivosImportados', on_delete=models.SET_NULL, null=True, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPO_PONTO)

    def __str__(self):
        return f'{self.funcionario.nome} - {self.data_hora} - {self.tipo}'

    class Meta:
        verbose_name = 'Ponto'
        verbose_name_plural = 'Pontos'



class Feriado(models.Model):
    empresa = models.ForeignKey('empresas.Empresa', on_delete=models.CASCADE, null=True, blank=True)
    data = models.DateField()
    nome = models.CharField(max_length=255)
    tipo = models.CharField(max_length=20, choices=FERIADOS)
    estado = models.CharField(max_length=2, null=True, blank=True)
    municipio = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f'{self.nome} - {self.data} - {self.tipo}'

    class Meta:
        verbose_name = 'Feriado'
        verbose_name_plural = 'Feriados'


class Fechamento(models.Model):
    funcionario_id = models.ForeignKey('funcionarios.Funcionario', on_delete=models.CASCADE)
    periodo_inicio = models.DateField()
    periodo_fim = models.DateField()
    horas_normais = models.DecimalField(max_digits=5, decimal_places=2)
    horas_extra_50 = models.DecimalField(max_digits=5, decimal_places=2)
    horas_extra_100 = models.DecimalField(max_digits=5, decimal_places=2)
    horas_noturnas = models.DecimalField(max_digits=5, decimal_places=2)
    faltas = models.IntegerField()
    dias_ferias = models.IntegerField()
    dias_afastamento = models.IntegerField()
    banco_horas = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    gerado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Fechamento {self.funcionario_id.nome} - {self.periodo_inicio} a {self.periodo_fim}'

    class Meta:
        verbose_name = 'Fechamento'
        verbose_name_plural = 'Fechamentos'


class BancoDeHoras(models.Model):
    funcionario_id = models.ForeignKey('funcionarios.Funcionario', on_delete=models.CASCADE)
    data = models.DateField()
    tipo = models.CharField(max_length=20, choices=TIPO_PAGAMENTO)  # 'credito' ou 'debito'
    horas = models.DecimalField(max_digits=5, decimal_places=2)
    origem = models.CharField(max_length=20, choices=PAGAMENTOS)  # 'extra' ou 'compensação'

    def __str__(self):
        return f'{self.funcionario_id.nome} - {self.tipo} - {self.horas} horas - {self.origem}'

    class Meta:
        verbose_name = 'Banco de Horas'
        verbose_name_plural = 'Banco de Horas'

class calendario(models.Model):
    empresa = models.ForeignKey('empresas.Empresa', on_delete=models.CASCADE)
    dia_semana = models.CharField(max_length=20, choices=DIA_SEMANA)
    ano = models.IntegerField()
    data = models.DateField()
    feriado = models.ForeignKey('Feriado', on_delete=models.SET_NULL, null=True, blank=True)
    descricao = models.CharField(max_length=255)

    def __str__(self):
        return f'{self.data} - {self.descricao}'

    class Meta:
        verbose_name = 'Calendário'
        verbose_name_plural = 'Calendário'