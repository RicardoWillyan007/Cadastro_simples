from django.shortcuts import render, redirect
from .models import Usuario
from django.db import IntegrityError

# Create your views here.

def home(request):
    return render(request, 'usuarios/home.html')


def usuarios(request):
    if request.method == "POST":
        nome = request.POST.get('nome')
        cpf = request.POST.get('cpf')
        try:
            Usuario.objects.create(nome=nome, cpf=cpf)
            return redirect('listagem_usuarios')
        except IntegrityError:
            return render(request, 'usuarios/home.html', {
                'erro': 'CPF já cadastrado'
            })
    lista_usuarios = Usuario.objects.all()

    return render(request, 'usuarios/usuarios.html', {
        'usuarios': lista_usuarios
    })


def cadastrar_usuario(request):
    if request.method == "POST":
        nome = request.POST.get('nome')
        cpf = request.POST.get('cpf')

        Usuario.objects.create(nome=nome, cpf=cpf)
        return redirect('listagem_usuarios')

    return redirect('home')

