from django.db import models
from django.contrib.auth.models import User

class Transaction(models.Model):

    TYPE_CHOICES = (
        ('entrada','entrada'),
        ('saida','saida'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tipo = models.CharField(choices=TYPE_CHOICES, max_length=50)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    descricao = models.TextField()
    data_transacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.tipo} {self.valor}'