from django.test import TestCase
from django.contrib.auth.models import User
from .models import Transaction

class TransactionTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="teste", password="123")
        self.transaction = Transaction.objects.create(
            user=self.user,
            tipo="entrada",
            valor=100,
            descricao="Salário"
        )

    def test_transaction_creation(self):
        self.assertEqual(self.transaction.tipo, "entrada")
        self.assertEqual(self.transaction.valor, 100)
        self.assertEqual(self.transaction.user.username, "teste")

        def test_create_transaction_invalid_value(self):
            data = {
                "tipo": "entrada",
                "valor": -50,
                "descricao": "Erro"
            }
            response = self.client.post("/api/transactions/", data)
            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
            self.assertIn("Valor invalido", str(response.data))