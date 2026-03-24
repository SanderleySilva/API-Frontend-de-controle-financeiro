from django.urls import path
from frontend.views import home, financeiro, relatorio, saldo, entrada, saida, historico

urlpatterns = [
    path('', home, name='home'),
    path('financeiro/', financeiro, name='financeiro'),
    path('relatorio/', relatorio, name='relatorio'),
    path('saldo/', saldo, name='saldo'),
    path('entrada/', entrada, name='entrada'),
    path('saida/', saida, name='saida'),
    path('historico/', historico, name='historico'),
]