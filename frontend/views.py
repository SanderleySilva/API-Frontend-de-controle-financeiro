from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from financeiro.models import Transaction
from django.db.models import Sum

@login_required(login_url='login')
def home(request):

    #receber usuário
    usuario = request.user
    return render(request, 'home.html', {'usuario': usuario})


@login_required(login_url='login')
def financeiro(request):
    #recebe os dados do formulário seguindo os campos do banco de dados(models)
    if request.method == 'POST':
        tipo = request.POST.get('tipo')
        valor = request.POST.get('valor')
        descricao = request.POST.get('descricao')

        #cria a trasação associando por usário
        Transaction.objects.create(
            user = request.user,
            tipo=tipo,
            valor=valor,
            descricao=descricao
        )
        return redirect('home') #depois de salvar a trasação redireciona para o endereço

    return render(request, 'financeiro/financeiro.html')




@login_required(login_url='login')
def relatorio(request):
    return render(request, 'relatórios/relatorios_page.html')


@login_required(login_url='login')
def saldo(request):

    #calcular saldo
    entrada = Transaction.objects.filter(user=request.user, tipo='entrada').aggregate(entrada = Sum('valor'))['entrada'] or 0
    saida = Transaction.objects.filter(user=request.user, tipo='saida').aggregate(saida=Sum('valor'))['saida'] or 0
    saldo = entrada - saida

    return render(
        request, 'relatórios/saldo.html',
        {'saldo': saldo}
    )

@login_required(login_url='login')
def entrada(request):
    #calcular entradas
    entrada = Transaction.objects.filter(user=request.user, tipo='entrada').aggregate(entrada = Sum('valor'))['entrada'] or 0
    entradas = Transaction.objects.filter(user=request.user, tipo='entrada').order_by('-data_transacao')

    return render(
        request, 'relatórios/entrada.html',
        {
            'entrada': entrada,
            'entradas': entradas
        }
    )

@login_required(login_url='login')
def saida(request):
    #calcular e mostrar saídas
    saidas = Transaction.objects.filter(user=request.user, tipo='saida').order_by('-data_transacao')
    saida = Transaction.objects.filter(user=request.user, tipo='saida').aggregate(saida=Sum('valor'))['saida'] or 0

    return render(
        request, 'relatórios/saida.html',
        {
            'saida': saida,
            'saidas': saidas
        }
    )

@login_required(login_url='login')
def historico(request):

    #entradas
    transacoes = Transaction.objects.filter(user=request.user).all().order_by('-data_transacao')

    return render(
        request, 'relatórios/historico.html',
        {
            'transacoes': transacoes
        }
    )

