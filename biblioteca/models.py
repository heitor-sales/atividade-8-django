from django.db import models

# O id é automaticamente gerado para as classes

class Autor(models.Model):
    nome = models.CharField(max_length=100, unique=True) 

    def __str__(self):
        return self.nome

class Editora(models.Model):
    nome = models.CharField(max_length=100, unique=True) 

    def __str__(self):
        return self.nome

class Livro(models.Model):
    isbn = models.CharField(max_length=13, unique=True)

    titulo = models.CharField(max_length=20)

    publicacao = models.DateField()

    preco = models.DecimalField(max_digits=6, decimal_places=2)

    estoque = models.IntegerField()
    
    # Chave estrangeira para Editora (no diagrama: Edidora_id INT)
    editora = models.ForeignKey(
        Editora, 
        on_delete=models.CASCADE, 
    )

    def __str__(self):
        return f"{self.titulo} ({self.isbn})"

class Publica(models.Model):
    # Chave estrangeira para Autor (no diagrama: Autor_id INT)
    autor = models.ForeignKey(
        Autor, 
        on_delete=models.CASCADE,
    )

    # Chave estrangeira para Livro (no diagrama: Livro_id INT)
    livro = models.ForeignKey(
        Livro, 
        on_delete=models.CASCADE,
    )

    # "livro_id" e "autor_id" em Publica devem ter unicidade.
    # Isso é usado para a garantia de unicidade de uma combinação de colunas (chave composta).
    class Meta:
        unique_together = ('autor', 'livro')
        
    def __str__(self):
        return f"Autor {self.autor.nome} publicou o livro {self.livro.titulo}"