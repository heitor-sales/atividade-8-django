from django.core.management.base import BaseCommand
from faker import Faker
import random
from biblioteca.models import Autor, Editora, Livro, Publica

class Command(BaseCommand):
    help = 'Gera 100 livros com autores e editoras vinculados'

    def handle(self, *args, **kwargs):
        faker = Faker('pt_BR')
        
        # 1. Garantir que existam Autores e Editoras
        # Se não tiver, cria 5 de cada para podermos usar
        if not Autor.objects.exists():
            self.stdout.write('Criando autores de teste...')
            for _ in range(5):
                # O loop garante nomes únicos para não dar erro no unique=True
                while True:
                    nome = faker.name()
                    if not Autor.objects.filter(nome=nome).exists():
                        Autor.objects.create(nome=nome)
                        break

        if not Editora.objects.exists():
            self.stdout.write('Criando editoras de teste...')
            for _ in range(5):
                while True:
                    nome = faker.company()
                    if not Editora.objects.filter(nome=nome).exists():
                        Editora.objects.create(nome=nome)
                        break

        # Carrega as listas para memória para sortear
        autores = list(Autor.objects.all())
        editoras = list(Editora.objects.all())

        self.stdout.write('Gerando 100 livros...')

        for _ in range(100):
            # Model define titulo com max_length=20. 
            # Faker.sentence() costuma ser maior, então vamos pegar só uma palavra
            # ou cortar a string para garantir.
            titulo_falso = faker.word().capitalize() 
            # Se a palavra for muito curta, adiciona um numero pra variar
            if len(titulo_falso) < 5:
                titulo_falso = f"{titulo_falso} {random.randint(1, 99)}"
            
            # Garante ISBN único (o faker.isbn13 às vezes repete, então usamos while)
            while True:
                isbn_falso = faker.isbn13()
                if not Livro.objects.filter(isbn=isbn_falso).exists():
                    break

            # 2. Cria o Livro
            livro = Livro.objects.create(
                isbn=isbn_falso,
                titulo=titulo_falso[:20], # Garante max 20 caracteres
                publicacao=faker.date_between(start_date='-30y', end_date='today'),
                preco=round(random.uniform(20.0, 200.0), 2),
                estoque=random.randint(0, 100),
                editora=random.choice(editoras) # Escolhe uma editora aleatória
            )

            # 3. Cria a relação na tabela Publica
            # Escolhe um autor aleatório
            autor_escolhido = random.choice(autores)
            
            # Cria o vínculo
            Publica.objects.create(livro=livro, autor=autor_escolhido)

        self.stdout.write(self.style.SUCCESS('Sucesso! 100 livros e publicações gerados.'))