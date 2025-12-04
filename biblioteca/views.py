from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib import messages # Útil para mensagens de sucesso/erro

from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponseNotAllowed # Necessário para o Logout seguro
from django.utils.http import url_has_allowed_host_and_scheme # Necessário para o Login seguro

from .models import Autor, Editora, Livro, Publica
from .forms import AutorForm, EditoraForm, LivroForm, PublicaForm, SignUpForm, SignInForm


# Define o número de itens por página de forma centralizada
ITENS_POR_PAGINA = 10


# ==============================================================================
# FUNÇÕES DE UTILIDADE (PAGINAÇÃO)
# ==============================================================================

def paginate_queryset(request, queryset, items_per_page):
    """Função auxiliar para aplicar a lógica de paginação."""
    page = request.GET.get('page', 1)
    paginator = Paginator(queryset, items_per_page)
    
    try:
        page_obj = paginator.page(page)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)
        
    return page_obj


# ==============================================================================
# VIEWS PARA AUTOR
# ==============================================================================

# Listar (READ)
def autor_list(request):
    autores_list = Autor.objects.all().order_by('nome')
    autores = paginate_queryset(request, autores_list, ITENS_POR_PAGINA)
    return render(request, 'biblioteca/autores/autor_list.html', {'autores': autores})

# Criar (CREATE)
def autor_create(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Autor criado com sucesso!')
            return redirect(reverse('autor_list'))
    else:
        form = AutorForm()
        
    return render(request, 'biblioteca/autores/autor_form.html', {'form': form})

# Editar (UPDATE)
def autor_update(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == 'POST':
        form = AutorForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Autor atualizado com sucesso!')
            return redirect(reverse('autor_list'))
    else:
        form = AutorForm(instance=autor)
        
    return render(request, 'biblioteca/autores/autor_form.html', {'form': form, 'autor': autor})

# Excluir (DELETE)
def autor_delete(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == 'POST':
        autor.delete()
        messages.warning(request, f'Autor "{autor.nome}" excluído.')
        return redirect(reverse('autor_list'))
        
    return render(request, 'biblioteca/autores/autor_delete.html', {'autor': autor})


# ==============================================================================
# VIEWS PARA EDITORA
# ==============================================================================

# Listar (READ)
def editora_list(request):
    editoras_list = Editora.objects.all().order_by('nome')
    editoras = paginate_queryset(request, editoras_list, ITENS_POR_PAGINA)
    return render(request, 'biblioteca/editoras/editora_list.html', {'editoras': editoras})

# Criar (CREATE)
def editora_create(request):
    if request.method == 'POST':
        form = EditoraForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Editora criada com sucesso!')
            return redirect(reverse('editora_list'))
    else:
        form = EditoraForm()
        
    return render(request, 'biblioteca/editoras/editora_form.html', {'form': form})

# Editar (UPDATE)
def editora_update(request, pk):
    editora = get_object_or_404(Editora, pk=pk)
    if request.method == 'POST':
        form = EditoraForm(request.POST, instance=editora)
        if form.is_valid():
            form.save()
            messages.success(request, 'Editora atualizada com sucesso!')
            return redirect(reverse('editora_list'))
    else:
        form = EditoraForm(instance=editora)
        
    return render(request, 'biblioteca/editoras/editora_form.html', {'form': form, 'editora': editora})

# Excluir (DELETE)
def editora_delete(request, pk):
    editora = get_object_or_404(Editora, pk=pk)
    if request.method == 'POST':
        editora.delete()
        messages.warning(request, f'Editora "{editora.nome}" excluída.')
        return redirect(reverse('editora_list'))
        
    return render(request, 'biblioteca/editoras/editora_delete.html', {'editora': editora})


# ==============================================================================
# VIEWS PARA LIVRO (PROTEGIDAS COM LOGIN)
# ==============================================================================

# Listar (READ) - Pública
def livro_list(request):
    livros_list = Livro.objects.all().order_by('titulo')
    livros = paginate_queryset(request, livros_list, ITENS_POR_PAGINA)
    return render(request, 'biblioteca/livros/livro_list.html', {'livros': livros})

# Criar (CREATE) - Protegida
@permission_required('biblioteca.add_livro', login_url='signin', raise_exception=True)
def livro_create(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livro criado com sucesso!')
            return redirect(reverse('livro_list'))
    else:
        form = LivroForm()
        
    return render(request, 'biblioteca/livros/livro_form.html', {'form': form})

# Editar (UPDATE) - Protegida
@permission_required('biblioteca.add_livro', login_url='signin', raise_exception=True)
def livro_update(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livro atualizado com sucesso!')
            return redirect(reverse('livro_list'))
    else:
        form = LivroForm(instance=livro)
        
    return render(request, 'biblioteca/livros/livro_form.html', {'form': form, 'livro': livro})

# Excluir (DELETE) - Protegida
@permission_required('biblioteca.add_livro', login_url='signin', raise_exception=True)
def livro_delete(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == 'POST':
        livro.delete()
        messages.warning(request, f'Livro "{livro.titulo}" excluído.')
        return redirect(reverse('livro_list'))
        
    return render(request, 'biblioteca/livros/livro_delete.html', {'livro': livro})


# ==============================================================================
# VIEWS PARA PUBLICA (RELACIONAMENTO N:N)
# ==============================================================================

# Listar (READ)
def publica_list(request):
    publicacoes_list = Publica.objects.all().order_by('id')
    publicacoes = paginate_queryset(request, publicacoes_list, ITENS_POR_PAGINA)
    return render(request, 'biblioteca/publica/publica_list.html', {'publicacoes': publicacoes})

# Criar (CREATE)
def publica_create(request):
    if request.method == 'POST':
        form = PublicaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Publicação criada com sucesso!')
            return redirect(reverse('publica_list'))
    else:
        form = PublicaForm()
        
    return render(request, 'biblioteca/publica/publica_form.html', {'form': form})

# Editar (UPDATE)
def publica_update(request, pk):
    publicacao = get_object_or_404(Publica, pk=pk)
    if request.method == 'POST':
        form = PublicaForm(request.POST, instance=publicacao)
        if form.is_valid():
            form.save()
            messages.success(request, 'Publicação atualizada com sucesso!')
            return redirect(reverse('publica_list'))
    else:
        form = PublicaForm(instance=publicacao)
        
    return render(request, 'biblioteca/publica/publica_form.html', {'form': form, 'publicacao': publicacao})

# Excluir (DELETE)
def publica_delete(request, pk):
    publicacao = get_object_or_404(Publica, pk=pk)
    if request.method == 'POST':
        publicacao.delete()
        messages.warning(request, 'Publicação excluída.')
        return redirect(reverse('publica_list'))
        
    return render(request, 'biblioteca/publica/publica_delete.html', {'publicacao': publicacao})


# ==============================================================================
# VIEWS DE AUTENTICAÇÃO
# ==============================================================================

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Cria a sessão do usuário (login automático)
            login(request, user)
            messages.success(request, 'Conta criada com sucesso! Bem-vindo(a).')
            return redirect('livro_list')
    else:
        form = SignUpForm()
    
    # Renderiza o template na pasta 'usuarios'
    return render(request, 'biblioteca/usuarios/sign_up.html', {'form': form})


def signin_view(request):
    # Se já estiver logado, redireciona
    if request.user.is_authenticated:
        return redirect('livro_list')

    if request.method == 'POST':
        form = SignInForm(request=request, data=request.POST)
        
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
            # Lógica de segurança para o redirecionamento 'next'
            next_url = request.POST.get('next') or request.GET.get('next')
            
            if next_url and url_has_allowed_host_and_scheme(
                next_url, 
                allowed_hosts={request.get_host()}
            ):
                return redirect(next_url)
            
            return redirect('livro_list')
    else:
        form = SignInForm()
    
    # Renderiza o template na pasta 'usuarios'
    return render(request, 'biblioteca/usuarios/login.html', {'form': form})


def logout_view(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    
    logout(request)
    return redirect('signin')