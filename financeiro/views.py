from rest_framework import viewsets, permissions
from financeiro.models import Transaction
from financeiro.serializers import TransactionSerializer


class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        #retorna apenas transações do usuário logado
        return Transaction.objects.filter(user=self.request.user)

