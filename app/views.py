from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password

from .models import Usuario
from .forms import UsuarioForm


def home(request):
    return render(request, 'usuarios/home.html')


def criar_usuario(request):

    if request.method == 'POST':
        form = UsuarioForm(request.POST)

        if form.is_valid():
            usuario = form.save(commit=False)

            usuario.password = make_password(
                form.cleaned_data['password']
            )

            usuario.save()

            return redirect('login')

    else:
        form = UsuarioForm()

    return render(
        request,
        'usuarios/formulario.html',
        {'form': form}
    )


def login_usuario(request):

    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            usuario = Usuario.objects.get(email=email)

            if check_password(password, usuario.password):

                request.session['usuario_id'] = usuario.id

                return redirect('area_usuario')

            else:
                erro = 'Email ou senha inválidos.'

        except Usuario.DoesNotExist:
            erro = 'Email ou senha inválidos.'

        return render(
            request,
            'usuarios/login.html',
            {'erro': erro}
        )

    return render(
        request,
        'usuarios/login.html'
    )


def logout_usuario(request):
    request.session.flush()

    return redirect('home')


def usuario_logado(request):

    usuario_id = request.session.get('usuario_id')

    if not usuario_id:
        return None

    try:
        usuario = Usuario.objects.get(pk=usuario_id)
        return usuario

    except Usuario.DoesNotExist:
        return None


def area_usuario(request):

    usuario = usuario_logado(request)

    if usuario is None:
        return redirect('login')

    return render(
        request,
        'usuarios/area.html',
        {'usuario': usuario}
    )
