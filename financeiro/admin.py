from django.contrib import admin
from financeiro.models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'tipo', 'valor', 'descricao', 'data_transacao')
    list_filter = ('tipo', 'descricao', 'data_transacao')
    search_fields = ('descricao', 'usuario__username')
