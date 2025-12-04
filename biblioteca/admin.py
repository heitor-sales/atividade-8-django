from django.contrib import admin

from .models import Autor, Editora, Livro, Publica

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome')
    search_fields = ('nome',)

@admin.register(Editora)
class EditoraAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome')
    search_fields = ('nome',)

@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('id', 'isbn', 'titulo', 'publicacao', 'preco', 'estoque', 'editora')
    
    # Para o caso de uso de chave estrangeira "editora__nome"
    search_fields = ('isbn', 'titulo', 'editora__nome') 

@admin.register(Publica)
class PublicaAdmin(admin.ModelAdmin):
    list_display = ('autor', 'livro')
    
    search_fields = ('autor__nome', 'livro__titulo')

# admin.site.register(Autor)
# admin.site.register(Editora)
# admin.site.register(Livro)
# admin.site.register(Publica)