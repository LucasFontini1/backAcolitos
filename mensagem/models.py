from django.db import models

class Mensagem(models.Model):
    nome = models.CharField(max_length=150, blank=True, null=True)
    comunidade = models.CharField(max_length=200, blank=True, null=True)
    mensagem = models.CharField(max_length=5000, blank=True, null=True)

    def __str__(self):
        return f"{self.nome} - {self.comunidade}"