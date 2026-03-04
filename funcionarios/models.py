from django.db import models



class Funcionario(models.Model):
    empresa = models.ForeignKey('empresas.Empresa', on_delete=models.CASCADE)
    id_funcionario = models.IntegerField(unique=True)
    nome = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, unique=True)
    telefone = models.CharField(max_length=20)
    matricula = models.CharField(max_length=255)
    cpf = models.CharField(max_length=14)
    cargo = models.CharField(max_length=255)
    data_admissao = models.DateField()
    data_demissao = models.DateField(null=True, blank=True)
    horario_id = models.IntegerField()
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.nome
    
    class Meta:
        verbose_name = 'Funcionário'
        verbose_name_plural = 'Funcionários'


class Ferias(models.Model):
    funcionario = models.ForeignKey('funcionarios.Funcionario', on_delete=models.CASCADE)
    data_inicio = models.DateField()
    data_fim = models.DateField()
    observacao = models.TextField()
    empresa = models.ForeignKey('empresas.Empresa', on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.funcionario.nome} - {self.data_inicio} a {self.data_fim}'

    class Meta:
        verbose_name = 'Férias'
        verbose_name_plural = 'Férias'

AFASTAMENTO = [
    ('atestado', 'Atestado'),
    ('licença', 'Licença'),
    ('INSS', 'INSS'),
    ('sindical', 'Sindical'),
    ('outro', 'Outro'),
]

class Afastamento(models.Model):
    funcionario = models.ForeignKey('funcionarios.Funcionario', on_delete=models.CASCADE)
    data_inicio = models.DateField()
    data_fim = models.DateField()
    tipo = models.CharField(max_length=20, choices=AFASTAMENTO)
    abonado = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.funcionario.nome} - {self.tipo} - {self.data_inicio} a {self.data_fim}'

    class Meta:
        verbose_name = 'Afastamento'
        verbose_name_plural = 'Afastamentos'