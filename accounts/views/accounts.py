from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

# Create your views here.

login_required
def pagina_inicial(request):
    usuario = request.user

    
    if usuario.is_superuser:
        return render(request, 'admin.html') 

    else:
        return render(request, 'comum.html')


def index(request):

    return render(request, 'index.html')


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        # O formulário manda 'email' e 'senha'
        email_recebido = request.POST.get('email')
        senha_recebida = request.POST.get('senha')

        # O truque: passamos o email no parâmetro 'username' do authenticate
        # O nosso EmailBackend vai receber isso e buscar pelo email!
        user = authenticate(request, username=email_recebido, password=senha_recebida)

        if user is not None:
            login(request, user)
            
            # --- LÓGICA DE REDIRECIONAMENTO (O Guardinha de Trânsito) ---
            
            # 1. É Gerente? (Verifica Grupo)
            if user.groups.filter(name='Gerente').exists():
                return redirect('gerencia') # Nome da rota do gerente
            
            # 2. É Administrador? (Superusuário)
            elif user.is_superuser:
                return redirect('admin') # Ou uma dashboard própria
            
            # 3. É Usuário Comum? (Sobrou)
            else:
                return redirect('comum') # Nome da rota comum
                
        else:
            # Se user for None (senha errada ou email não existe)
            messages.error(request, "E-mail ou senha inválidos, meu owner!")
    
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return HttpResponseRedirect('/login/')


def home_view(request):
    return render(request, 'home.html')


def gerencia_view(request):
    return render(request, 'gerencia.html')


def admin_view(request):
    return render(request, 'admin.html')