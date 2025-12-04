from django.urls import path
from . import views

urlpatterns = [
    # --- AUTORES ---
    path('autores/', views.autor_list, name='autor_list'),
    path('autores/novo/', views.autor_create, name='autor_create'),
    path('autores/editar/<int:pk>/', views.autor_update, name='autor_update'),
    path('autores/excluir/<int:pk>/', views.autor_delete, name='autor_delete'),

    # --- EDITORAS ---
    path('editoras/', views.editora_list, name='editora_list'),
    path('editoras/nova/', views.editora_create, name='editora_create'),
    path('editoras/editar/<int:pk>/', views.editora_update, name='editora_update'),
    path('editoras/excluir/<int:pk>/', views.editora_delete, name='editora_delete'),

    # --- LIVROS ---
    path('livros/', views.livro_list, name='livro_list'),
    path('livros/novo/', views.livro_create, name='livro_create'),
    path('livros/editar/<int:pk>/', views.livro_update, name='livro_update'),
    path('livros/excluir/<int:pk>/', views.livro_delete, name='livro_delete'),

    # --- PUBLICAÇÕES ---
    path('publica/', views.publica_list, name='publica_list'),
    path('publica/novo/', views.publica_create, name='publica_create'),
    path('publica/editar/<int:pk>/', views.publica_update, name='publica_update'),
    path('publica/excluir/<int:pk>/', views.publica_delete, name='publica_delete'),

    # --- USUÁRIOS ---
    path('signup/', views.signup_view, name='signup'), # Rota para Cadastrar
    path('signin/', views.signin_view, name='signin'), # Rota para Logar
    path('logout/', views.logout_view, name='logout'), # Rota para Sair
]