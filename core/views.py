from django.shortcuts import redirect, render


def home(request):
    return render(request, 'core/index.html')


def cadastro(request):
    if request.method == 'POST':
        dados = {
            'nome': request.POST.get('nome', ''),
            'cpf': request.POST.get('cpf', ''),
            'data_nascimento': request.POST.get('data_nascimento', ''),
            'ocupacao': request.POST.getlist('ocupacao'),
        }
        request.session['dados_cadastro'] = dados
        return redirect('sucesso')

    return render(request, 'core/cadastro.html')


def sucesso(request):
    dados = request.session.get('dados_cadastro', {})
    return render(request, 'core/sucesso.html', {'dados': dados})


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email', '')
        senha = request.POST.get('senha', '')

        if email == 'admin@email.com' and senha == '123':
            return redirect('perfil')

        return redirect('login')

    return render(request, 'core/login.html')


def perfil(request):
    return render(request, 'core/perfil.html')
